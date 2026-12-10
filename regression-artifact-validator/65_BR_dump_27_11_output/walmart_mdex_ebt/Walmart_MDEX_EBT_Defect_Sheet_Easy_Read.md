# Walmart MDEX EBT run 65BR-27-11 - defects explained simply

This is the easy-read version of [Walmart_MDEX_EBT_Defect_Demo_Sheet.md](Walmart_MDEX_EBT_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `walmart_mdex_ebt`, main part, 365 test cases · run key `walmart_mdex_ebt:main:20261130-172642-da3b0b` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**12 defects** in 362 test cases of the 365 test cases of this part · priority High 9 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Totals Request does not match the transactions of the flow](#p1) | High | TC-035029 | 8 | confirmed |
| 2 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p2) | High | TC-034904 | 52 | not reviewed - the same finding was sent to BUYPASS / SME on TC-034903 |
| 3 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-034759 | 87 | not reviewed - the same finding was rejected on TC-034758 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-034970 | 8 | not reviewed - the same finding was rejected on TC-034969 |
| 5 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p5) | High | TC-035155 | 1 | not reviewed - the same finding was rejected on TC-034856 |
| 6 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-034747 | 274 | not reviewed - the same finding was rejected on TC-034746 |
| 7 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-034812 | 31 | not reviewed - the same finding was rejected on TC-034774 |
| 8 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-034960 | 27 | not reviewed - the same finding was rejected on TC-034958 |
| 9 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-034857 | 1 | not reviewed |
| 10 | [Expected Response Code not stated for a step, or several codes accepted](#p10) | Medium | TC-034766 | 149 | not reviewed - the same finding was sent to BUYPASS / SME on TC-034857 |
| 11 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p11) | Low | TC-034747 | 33 | not reviewed |
| 12 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p12) | Low | TC-035165 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 8 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 3](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-035029** (BR57_TS9_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved ([test case line 247](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247)) |
| **Test data** | step 1: [TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json) · step 2: [TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json) · **step 3: [TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-035029.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the EF bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |
| **AI review** | **CONFIRMED** (medium): Worklist main C3: Opened all 3 requests and sidecars: a Merchandise Return of 1500 (count +1, amount -1500) and its Void of a Merchandise Return. Section 9.2 does not state the void's bucket effect (the sidecar says so too), but neither reading - the void cancels the return (no bucket) or leaves it (count 1, amount 1500 subtracted) - gives the file's count 00001, amount 00000000, grand total 00000000. |

**The test data lines - actual, then expected** (`TD-TC-035029.step3.totals.json`):

```jsonc
// line 5 - actual
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the EF bucket and send Grand Total 00000000
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232)
- **CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)
- **SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)

<details><summary>The other 7 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-035038](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255) | BR57_TS10_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035048](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L264) | BR57_TS11_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035056](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L271) | BR57_TS12_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278) | BR57_TS13_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285) | BR57_TS14_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292) | BR57_TS15_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035088](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L299) | BR57_TS16_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p2"></a>

### 2. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 52 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 1](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-034904** (BR57_TS5_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 143](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L143)) |
| **Test data** | step 1: [TD-TC-034904.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034904.step1.purchase.json) · **step 2: [TD-TC-034904.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034904.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-034904.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034904.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0928` |
| **Expected** | `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Note: test_data_meta/TD-TC-034904.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-034904.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0928",
// expected
"CardDiscretionaryBlockData": "2809",  // INFO: the wire message sends AccountNumber '=' this value: 5569946587263258=0928; D-16: expiry as YYMM - the original's MMYY 0928 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-034903 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main E3: Opened TD-TC-034903.step1.purchase.json and TD-TC-034903.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0132) and repeats 0132, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for EBT processing; that statement is not generalized to Walmart MDEX EBT. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 51 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034905](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L144) | BR57_TS5_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034906](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L145) | BR57_TS5_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034911](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L149) | BR57_TS5_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-034912](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L150) | BR57_TS5_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034913](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L151) | BR57_TS5_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034914](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L152) | BR57_TS5_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034915](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L153) | BR57_TS5_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034916](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L154) | BR57_TS5_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034917](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L155) | BR57_TS5_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034918](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L156) | BR57_TS5_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034936](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L169) | BR57_TS6_TC10 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034937](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L170) | BR57_TS6_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034938](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L171) | BR57_TS6_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034939](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L172) | BR57_TS6_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034944](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L176) | BR57_TS6_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-034945](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L177) | BR57_TS6_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034946](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L178) | BR57_TS6_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034947](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L179) | BR57_TS6_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034948](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L180) | BR57_TS6_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034949](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L181) | BR57_TS6_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034950](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L182) | BR57_TS6_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034951](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L183) | BR57_TS6_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034969](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196) | BR57_TS7_TC10 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034970](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197) | BR57_TS7_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034971](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L198) | BR57_TS7_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199) | BR57_TS7_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203) | BR57_TS7_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204) | BR57_TS7_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205) | BR57_TS7_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034979](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L206) | BR57_TS7_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207) | BR57_TS7_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208) | BR57_TS7_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209) | BR57_TS7_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210) | BR57_TS7_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-035060](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L274) | BR57_TS13_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035061](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L275) | BR57_TS13_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035062](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L276) | BR57_TS13_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035063](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L277) | BR57_TS13_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278) | BR57_TS13_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035068](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L281) | BR57_TS14_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035069](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L282) | BR57_TS14_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035070](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L283) | BR57_TS14_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035071](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L284) | BR57_TS14_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285) | BR57_TS14_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035076](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L288) | BR57_TS15_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289) | BR57_TS15_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035078](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L290) | BR57_TS15_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035079](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L291) | BR57_TS15_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292) | BR57_TS15_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035135](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L337) | BR57_TS99_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035137](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L339) | BR57_TS100_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p3"></a>

### 3. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 87 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 2](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-034759** (BR57_TS1_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L14)) |
| **Test data** | **step 1: [TD-TC-034759.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json)** · **step 2: [TD-TC-034759.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-034759.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0073` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| **What is the issue** | '0073' has Card Type '073', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-034759.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-034758 and rejected it (high confidence): Worklist main C2: Opened TD-TC-034758.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Walmart MDEX EBT test and Appendix E-2b lists 073 as a financial Prompt Code card type of the EBT family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 86 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034760](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L15) | BR57_TS1_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034761](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L16) | BR57_TS1_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034768](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L23) | BR57_TS1_TC26 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034769](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L24) | BR57_TS1_TC27 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034795](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L49) | BR57_TS2_TC14 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034796](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L50) | BR57_TS2_TC15 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034797](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L51) | BR57_TS2_TC16 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034798](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L52) | BR57_TS2_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034806](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L60) | BR57_TS2_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034807](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L61) | BR57_TS2_TC26 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034831](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L82) | BR57_TS3_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034832](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L83) | BR57_TS3_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034833](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L84) | BR57_TS3_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034834](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L85) | BR57_TS3_TC14 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034841](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L91) | BR57_TS3_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034842](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L92) | BR57_TS3_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034856](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103) | BR57_TS3_TC32 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-034870](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L115) | BR57_TS4_TC10 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034871](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L116) | BR57_TS4_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034872](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L117) | BR57_TS4_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034873](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L118) | BR57_TS4_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034880](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L124) | BR57_TS4_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034881](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L125) | BR57_TS4_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034903](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142) | BR57_TS5_TC10 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034904](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L143) | BR57_TS5_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034905](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L144) | BR57_TS5_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034906](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L145) | BR57_TS5_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034913](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L151) | BR57_TS5_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034914](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L152) | BR57_TS5_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034936](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L169) | BR57_TS6_TC10 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034937](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L170) | BR57_TS6_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034938](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L171) | BR57_TS6_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034939](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L172) | BR57_TS6_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034946](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L178) | BR57_TS6_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034947](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L179) | BR57_TS6_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034969](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196) | BR57_TS7_TC10 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034970](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197) | BR57_TS7_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034971](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L198) | BR57_TS7_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199) | BR57_TS7_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205) | BR57_TS7_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034979](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L206) | BR57_TS7_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-035002](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L224) | BR57_TS8_TC10 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-035003](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L225) | BR57_TS8_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035004](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L226) | BR57_TS8_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-035005](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L227) | BR57_TS8_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035012](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L233) | BR57_TS8_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035013](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L234) | BR57_TS8_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-035025](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L243) | BR57_TS9_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035026](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L244) | BR57_TS9_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035028](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L246) | BR57_TS9_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035034](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L251) | BR57_TS10_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035035](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L252) | BR57_TS10_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035037](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L254) | BR57_TS10_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035044](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L260) | BR57_TS11_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035045](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L261) | BR57_TS11_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035047](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L263) | BR57_TS11_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035052](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L267) | BR57_TS12_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035053](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L268) | BR57_TS12_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035055](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L270) | BR57_TS12_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035060](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L274) | BR57_TS13_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035061](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L275) | BR57_TS13_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035063](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L277) | BR57_TS13_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035068](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L281) | BR57_TS14_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035069](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L282) | BR57_TS14_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035071](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L284) | BR57_TS14_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035076](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L288) | BR57_TS15_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289) | BR57_TS15_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035079](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L291) | BR57_TS15_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035084](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L295) | BR57_TS16_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035085](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L296) | BR57_TS16_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035087](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L298) | BR57_TS16_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035125](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L327) | BR57_TS95_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035128](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L330) | BR57_TS96_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035131](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L333) | BR57_TS97_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035133](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L335) | BR57_TS98_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035135](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L337) | BR57_TS99_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035137](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L339) | BR57_TS100_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035139](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L341) | BR57_TS101_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035154](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L356) | BR57_TS17_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Sequence Number omitted → declined |
| [TC-035155](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357) | BR57_TS1_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined |
| [TC-035156](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L358) | BR57_TS17_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry Voucher ID one byte over its documented maximum length (10) → declined |
| [TC-035157](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L359) | BR57_TS17_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-035158](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L360) | BR57_TS2_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-035159](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L361) | BR57_TS1_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-035160](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L362) | BR57_TS17_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field EMV Chip Data Length sent empty → declined |
| [TC-035165](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L365) | BR57_TS1_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 8 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 2](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-034970** (BR57_TS7_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 197](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197)) |
| **Test data** | **step 1: [TD-TC-034970.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034970.step1.purchase.json)** · **step 2: [TD-TC-034970.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034970.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-034970.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034970.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-034970.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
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

**Note:** the AI review checked this same validator finding on TC-034969 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-034969.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Walmart MDEX EBT test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 7 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034971](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L198) | BR57_TS7_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199) | BR57_TS7_TC13 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205) | BR57_TS7_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034979](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L206) | BR57_TS7_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-035076](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L288) | BR57_TS15_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289) | BR57_TS15_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035079](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L291) | BR57_TS15_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p5"></a>

### 5. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 4](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d4)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-035155** (BR57_TS1_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined ([test case line 357](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357)) |
| **Test data** | step 1: [TD-TC-035155.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 357](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357)) → `test_objective` |
| **Actual** | `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

Only this test case has this defect.

<a id="p6"></a>

### 6. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 274 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 6](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-034747** (BR57_TS1_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-034747.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034747.json)** |
| **Where is the issue** | step 1, [TD-TC-034747.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034747.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0073` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| **What is the issue** | '0073' has Card Type '073', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-034747.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-034746 and rejected it (high confidence): Worklist main C5: Opened TD-TC-034746.json. The validator expects card type 020 (Credit) on every request, but this is a Walmart MDEX EBT test and Appendix E-2b lists 073 as a financial Prompt Code card type of the EBT family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 273 test cases with the same defect (ids only - click to open)</summary>

TC-034748 (BR57_TS1_TC6), TC-034749 (BR57_TS1_TC7), TC-034750 (BR57_TS1_TC8), TC-034751 (BR57_TS1_TC9), TC-034752 (BR57_TS1_TC10), TC-034753 (BR57_TS1_TC11), TC-034754 (BR57_TS1_TC12), TC-034755 (BR57_TS1_TC13), TC-034756 (BR57_TS1_TC14), TC-034757 (BR57_TS1_TC15), TC-034762 (BR57_TS1_TC20), TC-034763 (BR57_TS1_TC21), TC-034764 (BR57_TS1_TC22), TC-034765 (BR57_TS1_TC23), TC-034766 (BR57_TS1_TC24), TC-034767 (BR57_TS1_TC25), TC-034770 (BR57_TS1_TC28), TC-034771 (BR57_TS1_TC29), TC-034772 (BR57_TS1_TC30), TC-034773 (BR57_TS1_TC31), TC-034774 (BR57_TS1_TC32), TC-034775 (BR57_TS1_TC33), TC-034776 (BR57_TS1_TC34), TC-034777 (BR57_TS1_TC35), TC-034778 (BR57_TS1_TC36), TC-034779 (BR57_TS1_TC37), TC-034780 (BR57_TS1_TC38), TC-034782 (BR57_TS1_TC39), TC-034783 (BR57_TS2_TC2), TC-034784 (BR57_TS2_TC3), TC-034785 (BR57_TS2_TC4), TC-034786 (BR57_TS2_TC5), TC-034787 (BR57_TS2_TC6), TC-034788 (BR57_TS2_TC7), TC-034789 (BR57_TS2_TC8), TC-034790 (BR57_TS2_TC9), TC-034791 (BR57_TS2_TC10), TC-034792 (BR57_TS2_TC11), TC-034793 (BR57_TS2_TC12), TC-034794 (BR57_TS2_TC13), TC-034799 (BR57_TS2_TC18), TC-034800 (BR57_TS2_TC19), TC-034801 (BR57_TS2_TC20), TC-034802 (BR57_TS2_TC21), TC-034803 (BR57_TS2_TC22), TC-034804 (BR57_TS2_TC23), TC-034805 (BR57_TS2_TC24), TC-034808 (BR57_TS2_TC27), TC-034809 (BR57_TS2_TC28), TC-034810 (BR57_TS2_TC29), TC-034811 (BR57_TS2_TC30), TC-034812 (BR57_TS2_TC31), TC-034813 (BR57_TS2_TC32), TC-034814 (BR57_TS2_TC33), TC-034815 (BR57_TS2_TC34), TC-034816 (BR57_TS2_TC35), TC-034818 (BR57_TS2_TC36), TC-034819 (BR57_TS3_TC1), TC-034820 (BR57_TS3_TC2), TC-034822 (BR57_TS3_TC3), TC-034823 (BR57_TS3_TC4), TC-034824 (BR57_TS3_TC5), TC-034825 (BR57_TS3_TC6), TC-034827 (BR57_TS3_TC7), TC-034828 (BR57_TS3_TC8), TC-034829 (BR57_TS3_TC9), TC-034830 (BR57_TS3_TC10), TC-034835 (BR57_TS3_TC15), TC-034837 (BR57_TS3_TC16), TC-034838 (BR57_TS3_TC17), TC-034839 (BR57_TS3_TC18), TC-034840 (BR57_TS3_TC19), TC-034843 (BR57_TS3_TC22), TC-034844 (BR57_TS3_TC23), TC-034845 (BR57_TS3_TC24), TC-034846 (BR57_TS3_TC25), TC-034847 (BR57_TS3_TC26), TC-034849 (BR57_TS3_TC27), TC-034850 (BR57_TS3_TC28), TC-034853 (BR57_TS3_TC29), TC-034854 (BR57_TS3_TC30), TC-034855 (BR57_TS3_TC31), TC-034857 (BR57_TS3_TC33), TC-034858 (BR57_TS3_TC34), TC-034859 (BR57_TS4_TC1), TC-034861 (BR57_TS4_TC2), TC-034862 (BR57_TS4_TC3), TC-034863 (BR57_TS4_TC4), TC-034864 (BR57_TS4_TC5), TC-034866 (BR57_TS4_TC6), TC-034867 (BR57_TS4_TC7), TC-034868 (BR57_TS4_TC8), TC-034869 (BR57_TS4_TC9), TC-034874 (BR57_TS4_TC14), TC-034876 (BR57_TS4_TC15), TC-034877 (BR57_TS4_TC16), TC-034878 (BR57_TS4_TC17), TC-034879 (BR57_TS4_TC18), TC-034882 (BR57_TS4_TC21), TC-034883 (BR57_TS4_TC22), TC-034884 (BR57_TS4_TC23), TC-034885 (BR57_TS4_TC24), TC-034886 (BR57_TS4_TC25), TC-034888 (BR57_TS4_TC26), TC-034889 (BR57_TS4_TC27), TC-034892 (BR57_TS5_TC1), TC-034894 (BR57_TS5_TC2), TC-034895 (BR57_TS5_TC3), TC-034896 (BR57_TS5_TC4), TC-034897 (BR57_TS5_TC5), TC-034899 (BR57_TS5_TC6), TC-034900 (BR57_TS5_TC7), TC-034901 (BR57_TS5_TC8), TC-034902 (BR57_TS5_TC9), TC-034907 (BR57_TS5_TC14), TC-034909 (BR57_TS5_TC15), TC-034910 (BR57_TS5_TC16), TC-034911 (BR57_TS5_TC17), TC-034912 (BR57_TS5_TC18), TC-034915 (BR57_TS5_TC21), TC-034916 (BR57_TS5_TC22), TC-034917 (BR57_TS5_TC23), TC-034918 (BR57_TS5_TC24), TC-034919 (BR57_TS5_TC25), TC-034921 (BR57_TS5_TC26), TC-034922 (BR57_TS5_TC27), TC-034925 (BR57_TS6_TC1), TC-034927 (BR57_TS6_TC2), TC-034928 (BR57_TS6_TC3), TC-034929 (BR57_TS6_TC4), TC-034930 (BR57_TS6_TC5), TC-034932 (BR57_TS6_TC6), TC-034933 (BR57_TS6_TC7), TC-034934 (BR57_TS6_TC8), TC-034935 (BR57_TS6_TC9), TC-034940 (BR57_TS6_TC14), TC-034942 (BR57_TS6_TC15), TC-034943 (BR57_TS6_TC16), TC-034944 (BR57_TS6_TC17), TC-034945 (BR57_TS6_TC18), TC-034948 (BR57_TS6_TC21), TC-034949 (BR57_TS6_TC22), TC-034950 (BR57_TS6_TC23), TC-034951 (BR57_TS6_TC24), TC-034952 (BR57_TS6_TC25), TC-034954 (BR57_TS6_TC26), TC-034955 (BR57_TS6_TC27), TC-034958 (BR57_TS7_TC1), TC-034960 (BR57_TS7_TC2), TC-034961 (BR57_TS7_TC3), TC-034962 (BR57_TS7_TC4), TC-034963 (BR57_TS7_TC5), TC-034965 (BR57_TS7_TC6), TC-034966 (BR57_TS7_TC7), TC-034967 (BR57_TS7_TC8), TC-034968 (BR57_TS7_TC9), TC-034973 (BR57_TS7_TC14), TC-034974 (BR57_TS7_TC15), TC-034975 (BR57_TS7_TC16), TC-034976 (BR57_TS7_TC17), TC-034977 (BR57_TS7_TC18), TC-034980 (BR57_TS7_TC21), TC-034981 (BR57_TS7_TC22), TC-034982 (BR57_TS7_TC23), TC-034983 (BR57_TS7_TC24), TC-034984 (BR57_TS7_TC25), TC-034985 (BR57_TS7_TC26), TC-034986 (BR57_TS7_TC27), TC-034990 (BR57_TS7_TC28), TC-034991 (BR57_TS8_TC1), TC-034993 (BR57_TS8_TC2), TC-034994 (BR57_TS8_TC3), TC-034995 (BR57_TS8_TC4), TC-034996 (BR57_TS8_TC5), TC-034998 (BR57_TS8_TC6), TC-034999 (BR57_TS8_TC7), TC-035000 (BR57_TS8_TC8), TC-035001 (BR57_TS8_TC9), TC-035006 (BR57_TS8_TC14), TC-035008 (BR57_TS8_TC15), TC-035009 (BR57_TS8_TC16), TC-035010 (BR57_TS8_TC17), TC-035011 (BR57_TS8_TC18), TC-035014 (BR57_TS8_TC21), TC-035015 (BR57_TS8_TC22), TC-035016 (BR57_TS8_TC23), TC-035017 (BR57_TS8_TC24), TC-035018 (BR57_TS8_TC25), TC-035020 (BR57_TS8_TC26), TC-035021 (BR57_TS8_TC27), TC-035024 (BR57_TS9_TC1), TC-035027 (BR57_TS9_TC4), TC-035029 (BR57_TS9_TC6), TC-035030 (BR57_TS9_TC7), TC-035031 (BR57_TS9_TC8), TC-035033 (BR57_TS10_TC1), TC-035036 (BR57_TS10_TC4), TC-035038 (BR57_TS10_TC6), TC-035039 (BR57_TS10_TC7), TC-035040 (BR57_TS10_TC8), TC-035042 (BR57_TS11_TC1), TC-035043 (BR57_TS11_TC2), TC-035046 (BR57_TS11_TC5), TC-035048 (BR57_TS11_TC7), TC-035049 (BR57_TS11_TC8), TC-035051 (BR57_TS12_TC1), TC-035054 (BR57_TS12_TC4), TC-035056 (BR57_TS12_TC6), TC-035057 (BR57_TS12_TC7), TC-035059 (BR57_TS13_TC2), TC-035062 (BR57_TS13_TC5), TC-035064 (BR57_TS13_TC7), TC-035065 (BR57_TS13_TC8), TC-035067 (BR57_TS14_TC1), TC-035070 (BR57_TS14_TC4), TC-035072 (BR57_TS14_TC6), TC-035073 (BR57_TS14_TC7), TC-035075 (BR57_TS15_TC1), TC-035078 (BR57_TS15_TC4), TC-035080 (BR57_TS15_TC6), TC-035081 (BR57_TS15_TC7), TC-035083 (BR57_TS16_TC1), TC-035086 (BR57_TS16_TC4), TC-035088 (BR57_TS16_TC6), TC-035089 (BR57_TS16_TC7), TC-035091 (BR57_TS17_TC5), TC-035092 (BR57_TS17_TC6), TC-035093 (BR57_TS17_TC7), TC-035095 (BR57_TS18_TC1), TC-035096 (BR57_TS18_TC2), TC-035097 (BR57_TS18_TC3), TC-035099 (BR57_TS19_TC1), TC-035100 (BR57_TS19_TC2), TC-035102 (BR57_TS20_TC1), TC-035103 (BR57_TS20_TC2), TC-035105 (BR57_TS21_TC1), TC-035106 (BR57_TS21_TC2), TC-035108 (BR57_TS22_TC1), TC-035109 (BR57_TS22_TC2), TC-035111 (BR57_TS23_TC1), TC-035112 (BR57_TS23_TC2), TC-035114 (BR57_TS24_TC1), TC-035115 (BR57_TS24_TC2), TC-035117 (BR57_TS25_TC1), TC-035118 (BR57_TS26_TC1), TC-035119 (BR57_TS27_TC1), TC-035120 (BR57_TS28_TC1), TC-035121 (BR57_TS29_TC1), TC-035122 (BR57_TS30_TC1), TC-035123 (BR57_TS31_TC1), TC-035124 (BR57_TS95_TC1), TC-035126 (BR57_TS95_TC3), TC-035127 (BR57_TS96_TC1), TC-035129 (BR57_TS96_TC3), TC-035130 (BR57_TS97_TC1), TC-035132 (BR57_TS98_TC1), TC-035134 (BR57_TS99_TC1), TC-035136 (BR57_TS100_TC1), TC-035138 (BR57_TS101_TC1), TC-035140 (BR57_TS102_TC2), TC-035141 (BR57_TS103_TC1), TC-035142 (BR57_TS104_TC1), TC-035143 (BR57_TS105_TC1), TC-035144 (BR57_TS106_TC1), TC-035145 (BR57_TS107_TC1), TC-035146 (BR57_TS108_TC1), TC-035147 (BR57_TS109_TC1), TC-035148 (BR57_TS110_TC1), TC-035149 (BR57_TS111_TC1), TC-035150 (BR57_TS112_TC1), TC-035151 (BR57_TS113_TC1), TC-035152 (BR57_TS114_TC1), TC-035153 (BR57_TS115_TC1)

</details>

<a id="p7"></a>

### 7. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 6](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-034812** (BR57_TS2_TC31) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 66](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L66)) |
| **Test data** | step 1: [TD-TC-034812.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034812.step1.purchase.json) · **step 2: [TD-TC-034812.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034812.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-034812.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034812.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `EF  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'EF  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-034812.step2.totals.json`):

```jsonc
// line 20 - actual
"CardLabel": "EF  ",
// expected
"CardLabel": "EF  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

**Note:** the AI review checked this same validator finding on TC-034774 and rejected it (high confidence): Additional review of easy-read card P7 (FIELD_105_13, not in the worklist): opened TD-TC-034774.step1.purchase.json, TD-TC-034774.step2.totals.json. The totals request (line 20) uses the 'EF' category and EBT food stamp transactions (card type 073), which Section 9.2 groups under 'EF'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034847](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L97) | BR57_TS3_TC26 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034886](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L130) | BR57_TS4_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034919](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L157) | BR57_TS5_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034952](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L184) | BR57_TS6_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034984](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L211) | BR57_TS7_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-035018](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L239) | BR57_TS8_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-035029](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) | BR57_TS9_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035030](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248) | BR57_TS9_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035038](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255) | BR57_TS10_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035039](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L256) | BR57_TS10_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035048](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L264) | BR57_TS11_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035049](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L265) | BR57_TS11_TC8 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035056](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L271) | BR57_TS12_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035057](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L272) | BR57_TS12_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278) | BR57_TS13_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035065](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L279) | BR57_TS13_TC8 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285) | BR57_TS14_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035073](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L286) | BR57_TS14_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292) | BR57_TS15_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035081](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L293) | BR57_TS15_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035088](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L299) | BR57_TS16_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035089](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L300) | BR57_TS16_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035092](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L302) | BR57_TS17_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035096](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L305) | BR57_TS18_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035100](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L308) | BR57_TS19_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L310) | BR57_TS20_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035106](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L312) | BR57_TS21_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035109](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L314) | BR57_TS22_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035112](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L316) | BR57_TS23_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035115](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L318) | BR57_TS24_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |

</details>

<a id="p8"></a>

### 8. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 27 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 6](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-034960** (BR57_TS7_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 188](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L188)) |
| **Test data** | **step 1: [TD-TC-034960.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034960.json)** |
| **Where is the issue** | step 1, [TD-TC-034960.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034960.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-034960.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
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

**Note:** the AI review checked this same validator finding on TC-034958 and rejected it (high confidence): Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-034958.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Walmart MDEX EBT test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 26 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034961](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L189) | BR57_TS7_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-034962](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L190) | BR57_TS7_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-034963](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L191) | BR57_TS7_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-034965](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L192) | BR57_TS7_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-034966](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L193) | BR57_TS7_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-034967](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L194) | BR57_TS7_TC8 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-034968](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L195) | BR57_TS7_TC9 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-034973](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L200) | BR57_TS7_TC14 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-034974](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L201) | BR57_TS7_TC15 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-034975](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L202) | BR57_TS7_TC16 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with EBT Data Segment sent → approved |
| [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203) | BR57_TS7_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204) | BR57_TS7_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207) | BR57_TS7_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208) | BR57_TS7_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209) | BR57_TS7_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210) | BR57_TS7_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034984](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L211) | BR57_TS7_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034985](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L212) | BR57_TS7_TC26 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-034986](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L213) | BR57_TS7_TC27 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-034990](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L214) | BR57_TS7_TC28 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-035075](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L287) | BR57_TS15_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-035078](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L290) | BR57_TS15_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292) | BR57_TS15_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035081](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L293) | BR57_TS15_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035111](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L315) | BR57_TS23_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Balance Inquiry → approved |
| [TC-035112](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L316) | BR57_TS23_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |

</details>

<a id="p9"></a>

### 9. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 6](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-034857** (BR57_TS3_TC33) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 104](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L104)) |
| **Test data** | **step 1: [TD-TC-034857.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json)** |
| **Where is the issue** | step 1, [TD-TC-034857.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-034857.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '073' = see Appendix E.
// line 23 - actual
"ApprovalNumber": "",
// expected
"ApprovalNumber": "",  // D-11: Populate Approval Number.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.83** (printed 10-6), Section 10.1.2.2 Authorization Only Reversal Transaction: "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=83)
- **ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=58)

Only this test case has this defect.

<a id="p10"></a>

### 10. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 149 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 11](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-034766** (BR57_TS1_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 21](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L21)) |
| **Test data** | step 1: [TD-TC-034766.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034766.step1.purchase.json) · step 2: [TD-TC-034766.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034766.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 21](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L21)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-034857 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-034857.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 148 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034767](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L22) | BR57_TS1_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034768](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L23) | BR57_TS1_TC26 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034770](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L25) | BR57_TS1_TC28 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034771](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L26) | BR57_TS1_TC29 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034772](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L27) | BR57_TS1_TC30 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034773](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L28) | BR57_TS1_TC31 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034804](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L58) | BR57_TS2_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved |
| [TC-034805](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L59) | BR57_TS2_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034806](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L60) | BR57_TS2_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034808](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L62) | BR57_TS2_TC27 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034809](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L63) | BR57_TS2_TC28 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034810](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L64) | BR57_TS2_TC29 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034811](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L65) | BR57_TS2_TC30 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034819](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L72) | BR57_TS3_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved |
| [TC-034839](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L89) | BR57_TS3_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-034840](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L90) | BR57_TS3_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034841](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L91) | BR57_TS3_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034843](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L93) | BR57_TS3_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034844](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L94) | BR57_TS3_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034845](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L95) | BR57_TS3_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034846](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L96) | BR57_TS3_TC25 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034858](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L105) | BR57_TS3_TC34 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-034878](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L122) | BR57_TS4_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-034879](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L123) | BR57_TS4_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034880](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L124) | BR57_TS4_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034882](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L126) | BR57_TS4_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034883](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L127) | BR57_TS4_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034884](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L128) | BR57_TS4_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034885](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L129) | BR57_TS4_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034911](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L149) | BR57_TS5_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-034912](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L150) | BR57_TS5_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034913](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L151) | BR57_TS5_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034915](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L153) | BR57_TS5_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034916](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L154) | BR57_TS5_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034917](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L155) | BR57_TS5_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034918](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L156) | BR57_TS5_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034944](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L176) | BR57_TS6_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-034945](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L177) | BR57_TS6_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034946](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L178) | BR57_TS6_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034948](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L180) | BR57_TS6_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034949](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L181) | BR57_TS6_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034950](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L182) | BR57_TS6_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034951](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L183) | BR57_TS6_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203) | BR57_TS7_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204) | BR57_TS7_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205) | BR57_TS7_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207) | BR57_TS7_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208) | BR57_TS7_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209) | BR57_TS7_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210) | BR57_TS7_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-035010](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L231) | BR57_TS8_TC17 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-035011](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L232) | BR57_TS8_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-035012](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L233) | BR57_TS8_TC19 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035014](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L235) | BR57_TS8_TC21 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-035015](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L236) | BR57_TS8_TC22 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-035016](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L237) | BR57_TS8_TC23 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-035017](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L238) | BR57_TS8_TC24 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-035024](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L242) | BR57_TS9_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-035025](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L243) | BR57_TS9_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035026](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L244) | BR57_TS9_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035027](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L245) | BR57_TS9_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035028](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L246) | BR57_TS9_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035029](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) | BR57_TS9_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035030](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248) | BR57_TS9_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035031](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L249) | BR57_TS9_TC8 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-035033](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L250) | BR57_TS10_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-035034](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L251) | BR57_TS10_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035035](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L252) | BR57_TS10_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035036](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L253) | BR57_TS10_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035037](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L254) | BR57_TS10_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035038](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255) | BR57_TS10_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035039](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L256) | BR57_TS10_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035040](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L257) | BR57_TS10_TC8 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-035042](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L258) | BR57_TS11_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-035043](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L259) | BR57_TS11_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-035044](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L260) | BR57_TS11_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035045](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L261) | BR57_TS11_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035046](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L262) | BR57_TS11_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035047](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L263) | BR57_TS11_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035048](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L264) | BR57_TS11_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035049](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L265) | BR57_TS11_TC8 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035051](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L266) | BR57_TS12_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-035052](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L267) | BR57_TS12_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035053](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L268) | BR57_TS12_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035054](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L269) | BR57_TS12_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035055](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L270) | BR57_TS12_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035056](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L271) | BR57_TS12_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035057](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L272) | BR57_TS12_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035059](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L273) | BR57_TS13_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-035060](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L274) | BR57_TS13_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035061](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L275) | BR57_TS13_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035062](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L276) | BR57_TS13_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035063](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L277) | BR57_TS13_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278) | BR57_TS13_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035065](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L279) | BR57_TS13_TC8 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035067](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L280) | BR57_TS14_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-035068](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L281) | BR57_TS14_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035069](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L282) | BR57_TS14_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035070](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L283) | BR57_TS14_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035071](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L284) | BR57_TS14_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285) | BR57_TS14_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035073](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L286) | BR57_TS14_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035075](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L287) | BR57_TS15_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-035076](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L288) | BR57_TS15_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289) | BR57_TS15_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035078](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L290) | BR57_TS15_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035079](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L291) | BR57_TS15_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292) | BR57_TS15_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035081](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L293) | BR57_TS15_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035083](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L294) | BR57_TS16_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-035084](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L295) | BR57_TS16_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-035085](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L296) | BR57_TS16_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-035086](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L297) | BR57_TS16_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-035087](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L298) | BR57_TS16_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035088](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L299) | BR57_TS16_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035089](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L300) | BR57_TS16_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-035091](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L301) | BR57_TS17_TC5 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved |
| [TC-035092](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L302) | BR57_TS17_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035093](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L303) | BR57_TS17_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved |
| [TC-035095](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L304) | BR57_TS18_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved |
| [TC-035096](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L305) | BR57_TS18_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035097](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L306) | BR57_TS18_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved |
| [TC-035099](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L307) | BR57_TS19_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved |
| [TC-035100](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L308) | BR57_TS19_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035102](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L309) | BR57_TS20_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved |
| [TC-035103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L310) | BR57_TS20_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035105](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L311) | BR57_TS21_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved |
| [TC-035106](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L312) | BR57_TS21_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035108](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L313) | BR57_TS22_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Balance Inquiry → approved |
| [TC-035109](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L314) | BR57_TS22_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035111](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L315) | BR57_TS23_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Balance Inquiry → approved |
| [TC-035112](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L316) | BR57_TS23_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035114](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L317) | BR57_TS24_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved |
| [TC-035115](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L318) | BR57_TS24_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-035125](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L327) | BR57_TS95_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035128](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L330) | BR57_TS96_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035131](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L333) | BR57_TS97_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035133](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L335) | BR57_TS98_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035135](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L337) | BR57_TS99_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035137](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L339) | BR57_TS100_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035139](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L341) | BR57_TS101_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-035140](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L342) | BR57_TS102_TC2 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-035141](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L343) | BR57_TS103_TC1 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-035142](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L344) | BR57_TS104_TC1 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-035143](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L345) | BR57_TS105_TC1 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-035144](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L346) | BR57_TS106_TC1 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-035145](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L347) | BR57_TS107_TC1 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-035146](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L348) | BR57_TS108_TC1 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p11"></a>

### 11. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 33 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 14](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-034747** (BR57_TS1_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-034747.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034747.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 32 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034753](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L8) | BR57_TS1_TC11 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-034754](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L9) | BR57_TS1_TC12 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-034762](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L17) | BR57_TS1_TC20 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-034784](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L38) | BR57_TS2_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-034790](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L44) | BR57_TS2_TC9 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-034791](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L45) | BR57_TS2_TC10 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-034799](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L53) | BR57_TS2_TC18 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-034820](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L73) | BR57_TS3_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-034827](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L78) | BR57_TS3_TC7 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-034835](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L86) | BR57_TS3_TC15 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-034859](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L106) | BR57_TS4_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-034866](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L111) | BR57_TS4_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-034874](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L119) | BR57_TS4_TC14 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-034892](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L133) | BR57_TS5_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-034899](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L138) | BR57_TS5_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-034907](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L146) | BR57_TS5_TC14 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-034925](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L160) | BR57_TS6_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-034932](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L165) | BR57_TS6_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-034940](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L173) | BR57_TS6_TC14 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-034958](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187) | BR57_TS7_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-034965](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L192) | BR57_TS7_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-034973](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L200) | BR57_TS7_TC14 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-034991](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L215) | BR57_TS8_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-034998](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L220) | BR57_TS8_TC6 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-035006](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L228) | BR57_TS8_TC14 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-035154](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L356) | BR57_TS17_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Sequence Number omitted → declined |
| [TC-035156](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L358) | BR57_TS17_TC2 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry Voucher ID one byte over its documented maximum length (10) → declined |
| [TC-035157](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L359) | BR57_TS17_TC3 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-035158](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L360) | BR57_TS2_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-035159](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L361) | BR57_TS1_TC1 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-035160](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L362) | BR57_TS17_TC4 | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field EMV Chip Data Length sent empty → declined |
| [TC-035163](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L363) | BR57_TS102_TC1 | BUYPASS ATL105 Walmart MDEX EBT SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p12"></a>

### 12. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Walmart_MDEX_EBT_Defect_Demo_Sheet.md - Defect 14](Walmart_MDEX_EBT_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-035165** (BR57_TS1_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 365](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L365)) |
| **Test data** | step 1: [TD-TC-035165.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035165.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 365](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L365)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `walmart_mdex_ebt:main:20261130-172642-da3b0b` (validated 2026-11-30T17:27, status `finalized`).
- Only defects are listed. Not listed here: 5 points to confirm with BUYPASS / SME (68 test cases), 6 kinds of value awaited from the client or at run time (364 test cases), 7 findings the AI review checked and rejected (7 test cases), 255 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Walmart_MDEX_EBT_Defect_Demo_Sheet.md](Walmart_MDEX_EBT_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key walmart_mdex_ebt:main:20261130-172642-da3b0b`
