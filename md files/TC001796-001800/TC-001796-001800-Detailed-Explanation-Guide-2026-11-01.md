# Detailed Explanation Guide: Test Data Validation for TC-001796 to TC-001800

**Companion to:** [TC-001796-001800-Test-Data-Validation-2026-11-01.md](./TC-001796-001800-Test-Data-Validation-2026-11-01.md) (the short findings report)
**Date:** 2026-11-01
**Audience:** Managers, QA leads and reviewers who do **not** have payments-domain experience
**Rulebook quoted throughout:** *BUYPASS® Platform ATL105 Message Format Specifications, Software Version ATL105, Specification Release Version 2026-4, October 09, 2026*
- PDF: `regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf`
- Searchable text copy: `regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt`

> **Page numbers.** "p.84" means **PDF page 84**. The rulebook also prints its own page label in the header (for example "10-5" = chapter 10, page 5, or "Appendix J-2"). Both are given as **p.84 (10-5)**, so you can find the page in a PDF viewer or a printed copy. All quotes below are copied word-for-word from the 2026-4 rulebook.

---

## Contents

1. [Why this review was done](#1-why-this-review-was-done)
2. [Card payments in five minutes](#2-card-payments-in-five-minutes)
3. [How the ATL105 rulebook is organised](#3-how-the-atl105-rulebook-is-organised)
4. [Anatomy of one purchase message (box by box)](#4-anatomy-of-one-purchase-message-box-by-box)
5. [How the "Segment Length" is counted (worked examples)](#5-how-the-segment-length-is-counted-worked-examples)
6. [The two "hardware description" codes (Table 005 and Table 031)](#6-the-two-hardware-description-codes-table-005-and-table-031)
7. [Test case walkthroughs](#7-test-case-walkthroughs)
8. [Rulebook evidence pack (full quotes)](#8-rulebook-evidence-pack-full-quotes)
9. [Traceability chain](#9-traceability-chain)
10. [What happens next: actions and owners](#10-what-happens-next-actions-and-owners)
11. [Frequently asked questions](#11-frequently-asked-questions)

---

## 1. Why this review was done

An AI tool generated **test cases** (descriptions of situations to test) and **test data** (the actual messages to send) for Mastercard credit card purchases on the BUYPASS payment platform. Before anyone relies on them, we must confirm two things:

1. **Faithfulness:** does each test data file actually represent the situation its test case describes?
2. **Correctness:** does each message obey the ATL105 rulebook, so that the payment system can read it?

If either fails, the test either tests the wrong thing, giving false confidence, or fails for the wrong reason, wasting effort.

Five test cases (seven data files, because two tests have two steps each) were reviewed:

| Test case | Situation tested |
|---|---|
| TC-001796 | Normal card swipe, $15.00 purchase |
| TC-001797 | Card's main stripe line is damaged, so the till must use the backup line |
| TC-001798 | Card swiped on a till that has a tap (contactless) reader but no chip reader |
| TC-001799 | First card covers only part of the bill; a second card pays the rest |
| TC-001800 | First card covers only part of the bill; that partial payment is then cancelled |

---

## 2. Card payments in five minutes

### 2.1 The players

```
 Customer's card ──► Shop till (terminal / POS) ──► BUYPASS host ──► Mastercard / card issuer
                              ▲                          │
                              └──────── reply ◄──────────┘
```

- **Terminal / POS / device / till:** the machine at the shop counter.
- **Host (BUYPASS):** the payment company's central computer. It receives the till's message, forwards it to Mastercard and returns the answer.
- **Request:** the message the till sends. **Response:** the reply.
- **Response Code:** the one-character answer in the reply. The rulebook defines `0` as *"Approved–Purchase/Capture"* (p.404 (13-64)) and `F` as *"approval, partial amount approved"* (p.84 (10-5)).

### 2.2 How a card is read

| Method | What happens | Code used in the message ("PAN Entry Mode", p.638 (Appendix J-1)) |
|---|---|---|
| Swipe (magnetic stripe) | Card slides through a reader; the black stripe is read | `90`: *"Magnetic stripe read with full track data sent to the host"* |
| Typed by hand | Clerk types the card number | `01`: *"Manual/keyed"* |
| Follow-up message (cancel, completion) | Only card number + expiry are re-sent, never the full stripe | `02`: *"Magnetic stripe read with partial track data sent to the host"* |

### 2.3 The magnetic stripe has two lines ("tracks")

| | Track 1 | Track 2 |
|---|---|---|
| Contains | Card number, **cardholder name**, expiry, service code, bank data | Card number, expiry, service code, bank data (numbers only) |
| Divider between card number and the rest | `^` | `=` |
| Maximum combined size in ATL105 | 76 characters | 37 characters |
| Rulebook | p.365 (13-25) | p.364 (13-24) |

ATL105's rule (p.81 (10-2)): *"The default track that is sent to the host should be Track 2 if the device supports Track 2. If the device cannot read Track 2, then the device should send unaltered Track 1 before attempting manual entry."*

**Example of Track 2 data used in the test files:** `5159417392576181=300510138259706`
- `5159417392576181` = card number
- `3005` = expiry (year 30, month 05)
- `101` = service code (first digit `1` means the card has **no chip**; a chip card would start with `2`)
- `0138259706` = bank-private data

### 2.4 Partial approval, split tender and reversal

- **Partial approval:** the bill is $15.00, but the card can only cover, say, $10.00. The host replies `F` and puts $10.00 in the **Approved Amount** box. Rulebook p.84 (10-5): *"Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale."*
- **Split tender:** the remaining $5.00 is paid with a second card. Rulebook p.87 (10-8): *"A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response."*
- **Reversal (void):** cancelling an approved payment. Rulebook p.84 (10-5): *"The amount in a Reversal (Void) request must be the amount approved in the original transaction response when a transaction has been partially approved. BUYPASS supports reversal of a partially approved original authorization and NOT a partial reversal of an original transaction."*

In plain words: if only $10.00 was approved, the cancel message must say **$10.00**, not $15.00.

### 2.5 Sequence Number (the ticket number)

Every message carries a 6-digit ticket number.
- **New purchase → new number.** p.40 (2-5): *"Each time any financial transaction request is forwarded to BUYPASS, the financial transaction should be assigned a new Sequence Number."*
- **Cancel → same number as the purchase being cancelled.** p.84 (10-5): *"The Sequence Number must be the Sequence Number contained in the original transaction request."*

---

## 3. How the ATL105 rulebook is organised

| Part | PDF pages (approx.) | What it contains | Used in this review for |
|---|---|---|---|
| Chapter 2 | ~p.36-50 | Communications, time-outs, sequence numbers | Sequence Number and same-device rules (p.40) |
| Chapter 10 | ~p.80-130 | Business rules per card program (credit, debit…) | Track support (p.81), partial approval (p.84), RFID (p.86), split tender (p.87), follow-up card data (p.94) |
| Chapter 11 | ~p.160-220 | Message layouts (what blocks a message has) | Reply layout with Approved Amount (p.170-171) |
| Chapter 12 | ~p.220-340 | Each block ("data segment") field by field | Segment 100 (p.223-225), Segment 111 (p.246) |
| Chapter 13 | ~p.340-500 | Each individual box ("data element") defined | Card data (p.364-365), Number of Segments (p.395), Prompt Code (p.400-401), Response Code (p.404), Segment Length (p.406), Sequence Number (p.409), Partial Approval Indicator (p.440) |
| Appendix C | p.511 | Authorizer codes | Mastercard = credit (p.511) |
| Appendix E | p.521 | Card type codes | `020` = Credit (p.521) |
| Appendix G | p.545-546 | Transaction type codes | `0` purchase, `8` reversal |
| Appendix I | p.550-575 | "Variable Information" tables | Table 005 (p.555), Table 031 (p.569) |
| Appendix J | p.638-639 | Entry mode and PIN-capability codes | `90`, `02`, `01`; capability `1`, `8` |

---

## 4. Anatomy of one purchase message (box by box)

This is TC-001796's message ([TD-TC-001796.json](../test_data/TD-TC-001796.json)). It has a header plus two blocks.

### 4.1 Header

| Box | Value | Meaning | Rulebook |
|---|---|---|---|
| Message Format Version Identifier | `ATL105` | Which rulebook the message follows | p.391 (Element 55) |
| Number of Segments | `02` | How many blocks follow (100 and 111) | p.395 (13-55) |

### 4.2 Block 1: Segment 100 "Standard Message Data Segment"

Rulebook p.223 (12-6): *"It is the only required data segment on all Financial Transaction Request messages."* and *"All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator."*

| # | Box (Element no.) | Value in TD-TC-001796 | Plain meaning | Rulebook definition |
|---|---|---|---|---|
| 1 | Segment Type (85) | `100` | "This is block 100" | p.223: *"Fixed value: 100"* |
| 2 | Segment Length (84) | `089` | Block is 89 characters long | p.223: *"Identifies the data segment's length, including Segment Type's length and Field Separators."* |
| 3 | Information Byte (44) | `0` | Single message (not multi-part) | p.223: *"Indicates whether the request is a single-message request or a multimessage request."* |
| 4 | Terminal Identifier (102) | `JX72948216050257001` | Which till sent it | p.223: *"Identifies the device by Device Type, State Code, BUYPASS Merchant Number, and Device Number."* |
| 5 | Prompt Code (78) | `0` + `020` = `0020` | "Purchase" + "Credit card" | p.223: *"Identifies the Transaction Type and Card Type."* `0` = *"POS Purchase/Capture"* (p.545 (G-1)); `020` = *"Credit"* (p.521 (E-4)) |
| 6 | Account Number (2) | `5159417392576181` | Card number | p.224 (12-7): *"Identifies a portion of the cardholder's account number"* |
| 7 | Card Discretionary Block Data (12) | `300510138259706` | Expiry + service code + bank data | p.224: *"Identifies the card's expiration date and discretionary data."* |
| 8 | Encrypted PIN Block Data (33) | *(empty)* | No PIN for credit swipe | p.224, conditional |
| 9 | Pump/Lane Number (79) | *(empty)* | Not a fuel pump | p.224, conditional |
| 10 | Fuel Purchase Amount (41) | *(empty)* | No fuel bought | p.224, conditional |
| 11 | Nonfuel Amount (58) | `1500` | $15.00 (in cents) | p.224: *"total net dollar amount of all nonfuel, noncash, and nontax amounts"*, max 8 digits |
| 12 | Tax Amount (99) | *(empty)* | | p.224, conditional |
| 13 | Cash Amount (17) | *(empty)* | No cash back | p.224, conditional |
| 14 | Sequence Number (86) | `017961` | Ticket number | p.224: *"unique transaction sequence number assigned to and associated with a transaction throughout its life"* |
| 15 | Approval Number (5) | *(empty)* | Only used on follow-ups | p.224, conditional |
| 16 | Local Date and Local Time (49) | *(empty)* | | p.225, conditional |
| 17 | Partial Approval Indicator (121) | `1` | "This till can accept a partial approval" | p.440 (13-100): *"showing that the terminal is capable of partial authorization responses"* |

### 4.3 Block 2: Segment 111 "Variable Information Data Segment"

Rulebook p.246 (12-29): *"There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section. Field Separators are not between the elements in Variable Information Section. Field Separators are not between repetitions of Variable Information Section. A Field Separator follows the final Variable Information Section."*

The block holds small **"tables"**, each written as *table number (3) + length (3) + data*:

| Entry | Table no. | Length | Data | Meaning |
|---|---|---|---|---|
| 1 | `005` | `003` | `901` | `90` = swiped, full stripe sent; `1` = till has chip/PIN capability (p.555, p.638-639) |
| 2 | `031` | `002` | `12` | Till hardware = contact + contactless chip reader (p.569 (I-20)) |

---

## 5. How the "Segment Length" is counted (worked examples)

### 5.1 The rule

p.406 (13-66), Element 84 Segment Length, *Processing Rules*: *"This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements."*

If the declared length does not match the real length, the receiving computer reads the wrong number of characters and the whole message becomes garbled.

### 5.2 Worked example: Segment 100 in TC-001796

Below, `▲` is a Field Separator. Per p.364 (13-24), the card number and stripe data are joined by `=` *"instead of a Field Separator"*, which still counts as one character.

```
100▲089▲0▲JX72948216050257001▲0020▲5159417392576181=300510138259706▲▲▲▲1500▲▲▲017961▲▲▲1▲
```

| Box | Characters |
|---|---|
| `100` | 3 |
| `089` | 3 |
| `0` | 1 |
| `JX72948216050257001` | 19 |
| `0020` | 4 |
| `5159417392576181` | 16 |
| `300510138259706` | 15 |
| `1500` | 4 |
| `017961` | 6 |
| `1` | 1 |
| **Data subtotal** | **72** |
| Separators: one after each of the 17 boxes, including empty ones | **17** |
| **Total** | **89** → file says `089` ✅ |

### 5.3 Worked example: Segment 111

```
111▲026▲00500390103100212▲
```
3 (`111`) + 1 + 3 (`026`) + 1 + 17 (`005003901` + `03100212`) + 1 = **26** → file says `026` ✅

### 5.4 Why TC-001799 step 2 shows `093`, and why that is a problem

Step 2's amount box holds a placeholder (`<RemainingBalance = …>`), because the remainder is only known after the host replies. The declared length `093` only works if the amount is **8 digits long**, matching the dummy value `55105548` in the test case:

- Data without the amount: 3+3+1+19+4+16+15+6+1 = **68**
- + 8 (dummy amount) + 17 separators = **93**

The real remainder of a $15.00 bill is between 1 and 1,499 cents, so 1 to 4 digits. The correct length will be **86 to 89**. If the tool fills in the real amount but keeps `093`, the message is broken.

### 5.5 Why TC-001800 step 2 shows `088`, and why that is a problem

The cancel message sends only the expiry `2708` (4 characters) instead of full stripe data (correct, p.94 (10-15)). It also includes an Approval Number from the reply.

- Data without the amount: 3+3+1+19+4+16+4+6+6 (approval no.)+1 = **63**
- + 8 (dummy `63096215`) + 17 = **88**

The real approved amount is under $15.00 (1-4 digits), so the correct length is **82 to 85**.

---

## 6. The two "hardware description" codes (Table 005 and Table 031)

Both codes describe the till, and they **must not contradict each other**.

### 6.1 Table 005: how the card was read + what the till can do

p.555 (Appendix I-6): *"Point-of-Service Entry Mode Information … Table ID … Fixed value: 005 … Table Data … Fixed Len.: 3 … Note: The POS Entry Mode field must be populated for all transactions … Please refer to Appendix J."*

p.638 (Appendix J-1): *"A valid 3-digit Point-of-Service Entry Mode code has the following components: 2-digit PAN Entry Mode code in position nos. 1–2; 1-digit Terminal Capability Mode code in position no. 3."*

3rd digit choices, p.639 (Appendix J-2):

| Code | Rulebook text |
|---|---|
| 1 | *"PIN entry capability (including both EMV Contact and Contactless)"* |
| 2 | *"No PIN entry capability (including both EMV Contact and Contactless)"* |
| 8 | *"Contactless Magnetic Stripe Read Capability"* |

And the deciding rule (p.639 footnote): *"If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8; but For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8. The PIN Entry Capability Mode code 8 is reserved only for Contactless MSR."*

In plain words: **code 8 means "tap reader, no chip reader"**.

### 6.2 Table 031: what card-reading hardware the till has

p.569 (Appendix I-20): *"Terminal Capability values must be populated for all transactions … Once certified, the respective terminal capability values do not change regardless of the POS Entry Mode."*

| Code | Rulebook text |
|---|---|
| 02 | *"Magnetic stripe read capability (no contact or contactless chip)"* |
| 05 | *"Integrated circuit card (ICC) read capability"* |
| 06 | *"Contactless chip read capability (no contact chip)"* |
| **07** | *"Contactless magnetic stripe read capability (no contact or contactless chip capability)"* |
| **12** | *"Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities"* |

### 6.3 Consistent and inconsistent combinations

| Till really has | Table 005 3rd digit | Table 031 | Consistent? |
|---|---|---|---|
| Chip reader (contact + contactless) with PIN pad | `1` | `12` | ✅ (TC-001796, 1797, 1799, 1800) |
| Tap reader for stripe data, **no chip** | `8` | `07` | ✅ (what TC-001798 should have) |
| Tap reader, no chip (`8`) **but** declared chip reader | `8` | `12` | ❌ (what TC-001798 actually has) |

---

## 7. Test case walkthroughs

Each walkthrough follows the same pattern: **Goal → What ATL105 requires → What the test data contains → Verdict → Why → Fix.**

### 7.1 TC-001796: Normal swipe purchase ✅ PASS

**Goal:** prove that a basic $15.00 Mastercard swipe is approved.

**What ATL105 requires**
- Block 100 is mandatory (p.223 (12-6)).
- Block 111 with Table 031 must be present on every transaction (p.569 (I-20): *"must be populated for all transactions"*).
- Track 2 is the default (p.81 (10-2)).
- Prompt `0020`: purchase (p.545 (G-1)) + credit card (p.521 (E-4)).
- Swipe = entry mode `90` (p.638 (J-1)).
- Expected reply `0` (p.404 (13-64)). Because the till says it accepts partial approvals, `F` is also acceptable (p.84 (10-5)).

**What the file contains:** all 17 boxes of block 100 and both tables in block 111 match the test case exactly. The lengths count correctly (89 and 26). The card number is a valid Mastercard number, and the expiry (May 2030) is in the future.

**Verdict:** ✅ PASS. The data is correct and faithful to the test.

**Minor notes:** the shop "MERCHANT 01" is a placeholder until the client provides real merchant details. The Information Byte and Partial Approval Indicator values are provisional sample values.

---

### 7.2 TC-001797: Damaged Track 2 → Track 1 must be sent ❌ FAIL

**Goal:** prove the till correctly falls back to Track 1 when Track 2 cannot be read, and that the host approves it.

**What ATL105 requires**
- p.81 (10-2) and again p.94 (10-15): *"If the device cannot read Track 2, then the device should send unaltered Track 1 before attempting manual entry."*
- p.365 (13-25): *"if the Account Number is obtained from a Track 1 card reader (credit cards only), instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all unaltered data read from the card between, but not including, the Start Sentinel and End Sentinel. Account Number is considered the data before the first ^ character, and Card Discretionary Block Data is considered the data after the first ^ character. The ^ character is used instead of a Field Separator. For Non-TransArmor – Account Number and Card Discretionary Block Data combined do not exceed 76 bytes for Track 1 or 37 bytes for Track 2."*

**What the file contains**

| Box | TC-001796 (normal) | TC-001797 (should be Track 1) |
|---|---|---|
| Card number | `5159417392576181` | `5159417392576181` (identical) |
| Stripe data | `300510138259706` | `300510138259706` (identical, Track 2 format) |
| Divider used | `=` (Track 2) | `=` (Track 2) |
| Cardholder name present | No | No (Track 1 would include it) |
| Sequence Number | 017961 | 017971 (the only difference) |

**Verdict:** ❌ FAIL.

**Why it matters:** the test is labelled "Track 1 fallback", but it would send exactly the same message as the normal purchase. If it passed, the team would believe Track 1 handling works when it was never exercised. This is false coverage. The root cause is in the test case itself: its message is tagged `CARD_DATA_TRACK2`, contradicting its own instruction to use Track 1.

**Fix:** regenerate the test case and data with genuine Track 1 content, for example:

```
Account Number:                 B5159417392576181
Card Discretionary Block Data:  CARDHOLDER/TEST^3005101...   (everything after the first ^)
Combined length:                ≤ 76 characters (p.365)
```

Also use a different test card from TC-001796.

---

### 7.3 TC-001798: Swipe at a till with a tap reader but no chip reader ❌ FAIL

**Goal:** prove the till describes itself correctly when it has a contactless (RFID/tap) reader attached but no chip reader, even when the card is swiped.

**What ATL105 requires**
- p.86 (10-7): *"Even if the transaction is swiped, manually keyed, or uses a card type for which RFID is not applicable, Point-of-Sale Entry Mode must be populated correctly in the transaction request from the point-of-sale when an RFID receiver is present."*
- p.639 (J-2): this kind of till uses capability code **8**.
- p.569 (I-20): the matching hardware code is **07**, *"Contactless magnetic stripe read capability (no contact or contactless chip capability)"*. Once certified, it *"do[es] not change regardless of the POS Entry Mode."*

**What the file contains**

| Box | Value | Says | Matches the test? |
|---|---|---|---|
| Table 005 | `908` | swiped (`90`) on a tap-only, no-chip till (`8`) | ✅ |
| Table 031 | `12` | till **has** contact and contactless **chip** readers | ❌ |

**Verdict:** ❌ FAIL.

**Why it matters:** the message describes the same till in two contradictory ways: "no chip" and "has chip". The rulebook explicitly reserves code 8 for tills **without** chip capability (p.639). A real host or card network may reject the message or classify it wrongly. Because the rulebook says the hardware code never changes for a certified till (p.569), this cannot be fixed just by editing one value on the existing chip-capable M01 till. It needs a **separate till profile** that genuinely has no chip reader.

**Second, smaller gap:** the test title says "swiped/keyed", and p.86 covers both. Only the swiped variant (`90`) exists. A hand-typed variant would use entry mode `01` (p.638 (J-1)).

**Fix:** set Table 031 = `07` on a dedicated no-chip contactless till profile (keep Table 005 = `908`). Add a keyed variant (Table 005 = `018`), or rename the test to "swiped".

---

### 7.4 TC-001799: Partial approval → second card pays the rest ⚠️ CONDITIONAL PASS

**Goal:** card A gets a partial approval for a $15.00 bill; card B pays the remainder.

**What ATL105 requires**

| Rule | Rulebook |
|---|---|
| The till signals it accepts partial approvals (indicator `1`) | p.84 (10-5): *"This information is returned when a Partial Approval Indicator value of 1 is sent"* |
| Reply `F` + Approved Amount; till asks for the remaining balance | p.84 (10-5) |
| Remainder paid by another means = split tender | p.87 (10-8) |
| Second payment is a new transaction → new Sequence Number | p.40 (2-5) |
| A new purchase must not carry an Approval Number (otherwise it means "already pre-approved") | Element 5, p.368: an Approval Number in a Purchase Request means it *"is considered preauthorized"* (line 21573); rule BR-368-2 |
| Segment Length must match the content | p.406 (13-66) |

**What the files contain**

| Check | Step 1 (card A) | Step 2 (card B) | Result |
|---|---|---|---|
| Card | 5125542419315585 | 5183878570997608 | ✅ different cards |
| Till | JX72948216050257001 | JX72948216050257001 | ✅ same till |
| Prompt | 0020 | 0020 | ✅ purchase, credit |
| Amount | 1500 | `<RemainingBalance = step 1 Nonfuel Amount - step 1 response Approved Amount>` | ✅ correct formula |
| Sequence | 017991 | 017992 | ✅ new number |
| Approval Number | empty | empty | ✅ |
| Segment 100 length | 089 ✅ | **093** | ❌ calculated with dummy amount (see §5.4) |

**Verdict:** ⚠️ CONDITIONAL PASS. The logic is right, but the step 2 length will be wrong unless it is recalculated after the real remainder is filled in.

**Additional test-case issue:** the test case's dummy remainder `55105548` means $551,055.48, which is impossible as the remainder of a $15.00 bill. It also fits the 8-digit box size (p.224), so a format-only checker would not catch it.

**Dependencies:** a real client test card that triggers partial approval (the test status is `needs_client_input`), and a second test card.

---

### 7.5 TC-001800: Partial approval → cancel the partial payment ⚠️ CONDITIONAL PASS

**Goal:** card gets a partial approval; the till then cancels (reverses) that partial approval.

**What ATL105 requires**

| Rule | Rulebook |
|---|---|
| Cancel = Transaction Type `8` "Purchase reversal" | p.546 (G-2) |
| Cancel amount = amount **approved**, not amount requested | p.84 (10-5): *"must be the amount approved in the original transaction response … NOT a partial reversal"* |
| Approved amount comes back in the reply's "Approved Amount" box | p.84 (Element No. 6); reply layout p.170-171 (11-7, 11-8) |
| Same Sequence Number as the original | p.84 (10-5); p.409 (13-69): *"Sequence Number must persist in all the subsequent transactions that are associated with the initial authorization request."* |
| Follow-up card data = card number + 4-digit expiry only | p.94 (10-15): *"The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."* |
| Follow-up of a swiped (90) purchase uses entry mode 02 | p.638 footnote 1: *"They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used."* |

**What the files contain**

| Check | Step 1 (purchase) | Step 2 (cancel) | Result |
|---|---|---|---|
| Prompt | 0020 | **8020** | ✅ |
| Card | 5199141082730948 | 5199141082730948 | ✅ same card |
| Card data | full Track 2 `270810147316629` | `2708` (expiry only) | ✅ |
| Entry mode (Table 005) | `901` | `021` | ✅ |
| Sequence | 018001 | 018001 | ✅ reused |
| Approval Number | empty | `<ApprovalNumber from step 1 response>` | ✅ |
| Amount | 1500 | `<NonfuelAmount from step 1 response>` | ❌ wrong source |
| Segment 100 length | 089 ✅ | **088** | ❌ dummy values (see §5.5) |
| Partial Approval Indicator | 1 | 1 | ⚠️ needs SME decision |

**Verdict:** ⚠️ CONDITIONAL PASS, with one **High** defect.

**Why the amount placeholder is serious:** the reply from the host has no box called "Nonfuel Amount". The partially approved figure is in **Approved Amount** (Element 6). A test tool following the current label might take the original request's $15.00 and send a cancel for the full amount. The rulebook explicitly does not support that (p.84: *"NOT a partial reversal of an original transaction"*). The test would then fail or behave unpredictably for a reason that has nothing to do with the system under test.

**Fixes**
- Change the placeholder to `<Approved Amount (Element 6) from step 1 response>`.
- Recalculate Segment Length at runtime (82-85).
- Replace the impossible dummy amount `63096215` in the test case.
- Ask an SME whether the Partial Approval Indicator should be sent on a cancel message. p.440 (13-100) only describes it for transactions that can receive a partial approval.

---

### 7.6 Cross-cutting finding: wrong page reference for Table 005

All five test cases cite `source_page: 548` for Table 005. In the 2026-4 rulebook, p.548 is *Appendix H-2*. Table 005 *"Point-of-Service Entry Mode Information"* is actually on **p.555 (Appendix I-6)**. The data values are unaffected, but anyone verifying the test case manually would open the wrong page. **Defect D-ALL-01 (Medium, traceability).**

---

## 8. Rulebook evidence pack (full quotes)

Every finding depends on one of these passages. The line numbers refer to `extracted_text_new.txt` so the text can be located even without the PDF.

| # | PDF page (printed) | Section | Exact text | Line(s) |
|---|---|---|---|---|
| E1 | p.40 (2-5) | Ch. 2, time-outs / TOR | "A TOR must be sent from the same device as the original financial transaction request…" "Each time any financial transaction request is forwarded to BUYPASS, the financial transaction should be assigned a new Sequence Number…" | ~2183-2196 |
| E2 | p.81 (10-2) | 10.1.1.2 Track Support | "The default track that is sent to the host should be Track 2 if the device supports Track 2. If the device cannot read Track 2, then the device should send unaltered Track 1 before attempting manual entry." | 4052-4054 |
| E3 | p.84 (10-5) | 10.1.2.1 Partial Approval Transaction | "A Response Code (Element No. 83) value of F (Indicates 'approval, partial amount approved.')" / "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." / "The amount in a Reversal (Void) request must be the amount approved in the original transaction response when a transaction has been partially approved. BUYPASS supports reversal of a partially approved original authorization and NOT a partial reversal of an original transaction." / "The Sequence Number must be the Sequence Number contained in the original transaction request." | 4138-4154 |
| E4 | p.86 (10-7) | RFID service | "Even if the transaction is swiped, manually keyed, or uses a card type for which RFID is not applicable, Point-of-Sale Entry Mode must be populated correctly … when an RFID receiver is present." | 4234-4237 |
| E5 | p.87 (10-8) | Split Tender | "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | 4274 |
| E6 | p.94 (10-15) | 10.1.8.2 Track Support Requirements | "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." | 4569-4574 |
| E7 | p.170-171 (11-7, 11-8) | Financial Transaction Response layout | Reply contains "Approved Amount" and "Approval Number" | 8080 |
| E8 | p.223 (12-6) | 12.1 Standard Message Data Segment | "It is the only required data segment on all Financial Transaction Request messages." / "All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." / Segment Length: "Identifies the data segment's length, including Segment Type's length and Field Separators." | 12814-12863 |
| E9 | p.224 (12-7) | Segment 100 fields 6-15 | Nonfuel Amount max length 8; Sequence Number "unique transaction sequence number assigned to and associated with a transaction throughout its life" | 12881+ |
| E10 | p.246 (12-29) | 12.10 Variable Information Data Segment | "Field Separators are not between the elements in Variable Information Section… A Field Separator follows the final Variable Information Section." | 14205-14215 |
| E11 | p.364-365 (13-24, 13-25) | Element 2 Account Number | Track 2: split at "=". Track 1: "Account Number is considered the data before the first ^ character… combined do not exceed 76 bytes for Track 1 or 37 bytes for Track 2." | 21410-21437 |
| E12 | p.395 (13-55) | Element 63 Number of Segments | Number of segments, N, max 2 | 22783 |
| E13 | p.400-401 (13-60, 13-61) | Element 78 Prompt Code | "position no. 1 is the Transaction Type … position nos. 2–4 are the Card Type" | 23038-23080 |
| E14 | p.404 (13-64) | Element 83 Response Code | "0 Approved–Purchase/Capture" | 23209 |
| E15 | p.406 (13-66) | Element 84 Segment Length | "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators…" | 23314-23316 |
| E16 | p.409 (13-69) | Element 86 Sequence Number | "Sequence Number must persist in all the subsequent transactions that are associated with the initial authorization request." | 23448-23453 |
| E17 | p.440 (13-100) | Element 121 Partial Approval Indicator | "…showing that the terminal is capable of partial authorization responses." | 24882 |
| E18 | p.511 (C-1) | Authorizer codes | "03 MasterCard – Credit" | 28040 |
| E19 | p.521 (E-4) | Valid Card Type Codes | "020 Credit Credit" | 28504 |
| E20 | p.545-546 (G-1, G-2) | Valid Transaction Type Codes | "0 POS Purchase/Capture" / "8 Purchase reversal" | 29407, 29433 |
| E21 | p.555 (I-6) | Table 005 | "Point-of-Service Entry Mode Information … Fixed value: 005 … must be populated for all transactions" | 29813-29815 |
| E22 | p.569 (I-20) | Table 031 | Code list 00-12; "Once certified, the respective terminal capability values do not change regardless of the POS Entry Mode." | 30397-30438 |
| E23 | p.638 (J-1) | PAN Entry Mode codes | "01 Manual/keyed", "02 … partial track data", "90 … full track data"; footnote: reversals of a 90 purchase use 02 | 34735-34780 |
| E24 | p.639 (J-2) | Terminal PIN Entry Capability codes | "8 Contactless Magnetic Stripe Read Capability"; "Code 8 is reserved only for Contactless MSR" | 34792-34820 |

---

## 9. Traceability chain

```
BR-12B94100  (business requirement: Mastercard credit purchase, swipe)
  └── TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE  (scenario BR1_TS3)
        ├── TC-001796 (BR1_TS3_TC1, T1-PUR)           → TD-TC-001796.json                    → E2, E8-E15, E18-E23        → ✅
        ├── TC-001797 (BR1_TS3_TC3, T2-TRACK1)        → TD-TC-001797.json                    → E2, E11                    → ❌ D-1797-01, D-1797-02
        ├── TC-001798 (BR1_TS3_TC4, T2-RFID-TERMINAL) → TD-TC-001798.json                    → E4, E22, E23, E24          → ❌ D-1798-01, D-1798-02
        ├── TC-001799 (BR1_TS3_TC5, T4-PUR-SPLIT)     → TD-TC-001799.step1/step2             → E1, E3, E5, E7, E15        → ⚠️ D-1799-01, D-1799-02
        └── TC-001800 (BR1_TS3_TC6, T4-PUR-REVERSAL)  → TD-TC-001800.step1/step2             → E3, E6, E7, E15-E17, E20, E23 → ⚠️ D-1800-01…04
  Cross-cutting: all five TCs → E21 (Table 005 page) → D-ALL-01
```

| Defect | Severity | Test case | Evidence | File to fix | Owner |
|---|---|---|---|---|---|
| D-1797-01 | High | TC-001797 | E2, E11 | Test case + TD-TC-001797.json | AI generator / test design |
| D-1797-02 | Low | TC-001797 | — | TD-TC-001797.json | Test data |
| D-1798-01 | High | TC-001798 | E22, E24 | Test case + TD-TC-001798.json + merchant/till profile | Test design + client (till profile) |
| D-1798-02 | Low | TC-001798 | E4, E23 | Test case | Test design |
| D-1799-01 | Medium | TC-001799 | E8, E15 | TD-TC-001799.step2.split-tender.json | Test data / execution harness |
| D-1799-02 | Medium | TC-001799 | E3 | Test case | AI generator |
| D-1800-01 | High | TC-001800 | E3, E7 | TD-TC-001800.step2.reversal.json | Test data |
| D-1800-02 | Medium | TC-001800 | E15 | TD-TC-001800.step2.reversal.json | Test data / execution harness |
| D-1800-03 | Medium | TC-001800 | E3 | Test case | AI generator |
| D-1800-04 | Low | TC-001800 | E17 | TD-TC-001800.step2.reversal.json | SME |
| D-ALL-01 | Medium | All 5 | E21 | All 5 test cases (`source_page`) | AI generator |

---

## 10. What happens next: actions and owners

| Priority | Action | Owner | Unblocks |
|---|---|---|---|
| 1 | Correct the reversal amount placeholder to Approved Amount (Element 6) | Test data owner | TC-001800 |
| 2 | Regenerate TC-001797 with genuine Track 1 data | AI generator team | TC-001797 |
| 3 | Create a no-chip contactless till profile; set Table 031 = `07` for TC-001798 | Test design + client | TC-001798 |
| 4 | Make Segment Length a runtime-calculated value for all multi-step tests | Execution harness owner | TC-001799, TC-001800 and similar flows |
| 5 | Replace impossible dummy amounts with values < original amount | AI generator team | TC-001799, TC-001800 |
| 6 | Fix the Table 005 page reference (548 → 555) | AI generator team | Traceability for all tests |
| 7 | Obtain partial-approval test cards and real merchant details | Client | TC-001799, TC-001800 |
| 8 | SME decision on the Partial Approval Indicator in reversals | SME | TC-001800 |

---

## 11. Frequently asked questions

**Q: If the test data matches the test case exactly, how can it fail?**
A: Because the test case itself can be wrong. For TC-001797 and TC-001798, the data faithfully copies a test case whose own message contradicts its stated purpose (TC-001797) or the rulebook (TC-001798). Both were checked against the rulebook, not just against each other.

**Q: Why are TC-001799 and TC-001800 "conditional" rather than "fail"?**
A: Their logic and links are correct. The problems appear only when the test tool fills in the real values at run time. If the tool recalculates the length and uses the correct reply field, they will work. That is the "condition".

**Q: Was anything sent to the real payment system?**
A: No. This is a desk review against the rulebook. A live or simulator run is still needed for final proof.

**Q: How confident are the page numbers?**
A: Every quoted page was located automatically in the text copy of the 2026-4 PDF, using its page markers, and cross-checked against the printed header labels. Section 8 lists the line numbers so anyone can repeat the check.

**Q: Has a payments expert approved these findings?**
A: Not yet. The findings are grounded in the rulebook text, but SME approval is still required before they are treated as final, particularly D-1800-04.
