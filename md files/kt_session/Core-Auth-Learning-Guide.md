# Core Auth – Learning Guide (detailed, with examples)

**For:** QE / test engineers who are new to payments
**Level:** Beginner to intermediate
**Companion to:** [Core-Auth-KT-Session.md](Core-Auth-KT-Session.md). The KT document is the short version for the 60-minute session. This guide is the long version. It explains each topic step by step, works through real files from this repo, and ends each module with practice questions and answers.

> **What you will be able to do at the end**
> 1. Explain what happens when a card is used, in plain words.
> 2. Open any ATL105 test data file and say what each field means.
> 3. Count a segment length and spot a wrong one.
> 4. Check multi-step tests: reversal, time-out reversal, partial approval, totals.
> 5. Decide **FAIL / BLOCKED / REVIEW / PASS** and write a defect with a spec reference.

---

## Contents

- [How to use this guide](#how-to-use-this-guide)
- [Module 1 – How a card payment works](#module-1--how-a-card-payment-works)
- [Module 2 – Card data](#module-2--card-data)
- [Module 3 – Reading an ATL105 request](#module-3--reading-an-atl105-request)
- [Module 4 – Counting segment lengths](#module-4--counting-segment-lengths)
- [Module 5 – Transaction flows](#module-5--transaction-flows)
- [Module 6 – Time-outs and time-out reversals](#module-6--time-outs-and-time-out-reversals)
- [Module 7 – Responses and decline codes](#module-7--responses-and-decline-codes)
- [Module 8 – Totals and settlement](#module-8--totals-and-settlement)
- [Module 9 – Product codes and fleet data](#module-9--product-codes-and-fleet-data)
- [Module 10 – EMV chip data](#module-10--emv-chip-data)
- [Module 11 – Stand-in, offline and store-and-forward](#module-11--stand-in-offline-and-store-and-forward)
- [Module 12 – Fraud and risk signals in test data](#module-12--fraud-and-risk-signals-in-test-data)
- [Module 13 – Debit rules](#module-13--debit-rules)
- [Module 14 – Reviewing a test case end to end](#module-14--reviewing-a-test-case-end-to-end)
- [Module 15 – Troubleshooting scenarios](#module-15--troubleshooting-scenarios)
- [Module 16 – Practice lab](#module-16--practice-lab)
- [What to read next](#what-to-read-next)

---

## How to use this guide

### Learning path

| Level | Modules | After this you can |
|---|---|---|
| 1. Basics | 1, 2 | Explain a payment and read card data |
| 2. Messages | 3, 4 | Decode an ATL105 request and count segment lengths |
| 3. Flows | 5, 6, 7, 8 | Check reversals, time-out reversals, partial approvals, responses and totals |
| 4. Specialist | 9 to 13 | Check product and fleet data, chip data, stand-in, fraud signals and debit rules |
| 5. On the job | 14, 15, 16 | Review a full test case, troubleshoot a problem, practise |

Do the **Check yourself** questions at the end of each module before you move on. Answers are hidden. Click **Show answers** to see them.

### Conventions

| Symbol or term | Meaning |
|---|---|
| `▲` | Field Separator. One character on the wire. |
| `\` | Product Data Field Delimiter. Used only in Segment 102. |
| `·` | One space character, shown where spaces matter |
| `1500` | An amount. Two decimal places are implied, so `1500` = $15.00 |
| E58 | ATL105 Element No. 58 (here: Nonfuel Amount) |
| §2.3.4 | ATL105 section number |
| App. J | ATL105 Appendix J |
| p.393 | PDF page in ATL105 release **2026-4** |

**Source labels** (same as the KT document):

| Label | Meaning |
|---|---|
| **[ATL105]** | BUYPASS ATL105 Message Format Specifications, release 2026-4 ([PDF](../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf), [text extract](../../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt)) |
| **[PSPC]** | Conexxus Payment System Product Codes ([v3.7 PDF](../../regression-artifact-validator/specifications/ATL105/docs/specs/Conexxus_Payment_System_Product_Codes_Version_3.7_2015-09-04.pdf)) |
| **[REPO]** | Seen in this repository |
| **[INDUSTRY]** | General payments knowledge (ISO 8583, EMV, networks). Confirm project details with an SME before using it as a test oracle. |

**Example labels:**
- **Real file**: taken from this repo (a link is given). Many real files contain defects. Finding them is part of the exercise.
- **Illustrative**: built by us from the spec rules to explain a point. It is not a real host message.

### Page finder (ATL105 2026-4)

Section, element and appendix numbers stay the same between releases. PDF page numbers change, so always say which release you used.

| Topic | Where | PDF page |
|---|---|---|
| Time-outs and TOR | §2.3, §2.3.1, §2.3.4 | 39, 40, 47 |
| Fuel pump (AFP) processing | §8.1 | 60–63 |
| Shift and settlement totals | §9.3 | 77–78 |
| Partial approval (credit) | §10.1.2.1 | 84 |
| Authorization-only reversal (cancellation) | §10.1.2.2 | 85 |
| Card data on follow-on transactions (`PAN=YYMM`) | §10.1.8.2 | 94–95 |
| Debit: completion, PIN, manual entry | §10.2.1.2 to §10.2.1.4 | 96 |
| EBT has no stand-in | §10.5.1.4 | 112 |
| EMV supported transactions; EMV data not required on reversals | §10.14.2.4 | 161 |
| Financial transaction response layout | §11.1.2 | 170–173 |
| Totals request | §11.4.1.1 | 178 |
| EMV financial request | §11.8.1 | 204 |
| Segment 100 Standard Message Data | §12.1 | 223–225 |
| Segment 101 Fleet Data | §12.2 | 226–228 |
| Segment 102 Product Code Data | §12.3 | 229–231 |
| Segment 105 Totals Data | §12.6 | 235–237 |
| Segment 111 Variable Information Data | §12.10 | 246 |
| Segment 130 EMV Request Data | §12.20 | 270–271 |
| EMV Terminal Floor Limits (DL8) | §12.49 | 337 |
| E2 Account Number | Chapter 13 | 363–365 |
| E5 Approval Number, E6 Approved Amount | Chapter 13 | 368 |
| E12 Card Discretionary Block Data | Chapter 13 | 371–372 |
| E58 Nonfuel Amount | Chapter 13 | 393 |
| E63 Number of Segments | Chapter 13 | 395 |
| E78 Prompt Code | Chapter 13 | 400–401 |
| E83 Response Code | Chapter 13 | 403–405 |
| E84 Segment Length | Chapter 13 | 406–407 |
| E86 Sequence Number | Chapter 13 | 409 |
| E102 Terminal Identifier | Chapter 13 | 417–418 |
| E105 Totals Date | Chapter 13 | 419 |
| E121 Partial Approval Indicator | Chapter 13 | 440 |
| E188 EMV Card Sequence Number, E189 EMV Chip Data Length | Chapter 13 | 477 |
| E190 EMV Chip Data | Chapter 13 | 478 |
| App. B POS Purchase Example | Appendix B | 505–510 |
| App. C Authorizer Codes | Appendix C | 511–512 |
| App. D State Codes | Appendix D | 514–517 |
| App. E Card Type Codes | Appendix E | 518–522 |
| App. F Product Codes | Appendix F | 523–544 |
| App. G Transaction Type Codes | Appendix G | 545–546 |
| App. H Decline Codes | Appendix H | 547–549 |
| App. I Table 030 (POS Condition Code), Table 031 (Terminal Capability) | Appendix I | 568, 569 |
| App. J POS Entry Mode | Appendix J | 638–639 |
| App. K Host-based Purchase Restriction (uses PSPC) | Appendix K | 665–666 |
| App. R EMV Chip Data Example | Appendix R | 697 |
| App. T `EMVYES` / `EMVNOT` | Appendix T | 701 |

---

# Module 1 – How a card payment works

## 1.1 One payment, start to finish

**Story (illustrative).** Priya buys snacks for $15.00 in a fuel station shop. She inserts her Mastercard credit card into the chip reader at the counter.

| Step | What happens | What it looks like in our data |
|---|---|---|
| 1 | The chip and the terminal talk. The chip creates a one-time code, called a **cryptogram**, for this purchase only. | Segment 130, chip tag `9F26` |
| 2 | The terminal builds an ATL105 request and starts a **30-second timer**. | Prompt Code `0020`, amount `1500`, Sequence Number `000001` |
| 3 | BUYPASS (the Fiserv host) checks the message and the terminal. It sees a credit card and finds the right authorizer. | Card Type `020`. Authorizer Code `03` = MasterCard |
| 4 | BUYPASS sends the request to Mastercard. Mastercard passes it to Priya's bank, the **issuer**. | Network message (ISO 8583 based) |
| 5 | The issuer checks: Is the card genuine? Is it blocked? Is there enough credit? Does it look like fraud? It says **yes**. | – |
| 6 | The answer comes back to the terminal, usually in 1 to 3 seconds. | Response Code `0` = approved purchase. Approval Number, for example `123456` |
| 7 | The receipt prints "APPROVED". | Terminal Display/Printer Message |
| 8 | Later, the merchant's business day closes and the money moves. This is **settlement**. | Totals request (Module 8), Settlement Date in the response |

```mermaid
sequenceDiagram
    participant T as Terminal
    participant B as BUYPASS host
    participant N as Mastercard
    participant I as Issuer bank
    T->>B: ATL105 request 0020, amount 1500, sequence 000001
    Note over T: 30-second timer starts
    B->>N: Authorization request
    N->>I: Authorization request
    I-->>N: Approved
    N-->>B: Approved
    B-->>T: Response Code 0, Approval Number 123456
    Note over T: Receipt prints APPROVED
```

**Key idea:** approval is **not** payment. Step 6 only means "the bank agrees and puts the money on hold". The money moves later, in settlement.

## 1.2 The five players

| Player | Plain meaning | In the story |
|---|---|---|
| Cardholder | The person who pays | Priya |
| Merchant | The business that accepts the card | The fuel station |
| Acquirer / processor | Works for the merchant. Receives card requests and routes them. | **BUYPASS** (Fiserv) |
| Card network | Connects acquirers and issuers. Sets the rules. | Mastercard |
| Issuer | The cardholder's bank. Holds the money or credit line and makes the final yes or no. | Priya's bank |

## 1.3 Authorization, completion, clearing and settlement [INDUSTRY]

**Illustrative example: pay at the pump.**

| Stage | Question it answers | When | Example |
|---|---|---|---|
| Authorization | "May this card pay up to $X?" The money is put **on hold**. | Real time (seconds) | Before fuelling, the pump asks for $100.00. The bank holds $100.00. |
| Completion (capture) | "The final amount is $Y." | After the sale | The customer pumps $42.50. The pump sends a completion for $42.50. |
| Clearing | The final details are exchanged between acquirer, network and issuer. | Batch, usually daily | The $42.50 record goes to Mastercard and the issuer. |
| Settlement | The money moves from the issuer to the network, the acquirer and the merchant. | Usually the next day | The station receives $42.50, minus fees. |

In ATL105 terms: authorization only is Transaction Type `3` (attended) or `5` (customer-activated, for example the pump). The completion is `0` or `4`. Settlement totals are covered in Module 8.

**Mastercard preauthorization vs final authorization [ATL105 App. G].** BUYPASS presents transactions to Mastercard in two ways:

| BUYPASS transaction | Presented to Mastercard as | Meaning | Chargeback protection |
|---|---|---|---|
| Authorization, Completion, Auth Cancellation | **Preauthorization** | Amount is an estimate and may change | 30 calendar days |
| Sale, Sale Reversal, Merchandise Return, Void of Merchandise Return | **Final Authorization** | Exact amount is known | 7 calendar days |

Example: the $100.00 pump authorization is a preauthorization. Priya's $15.00 shop sale is a final authorization.

## 1.4 Kinds of cards you will see

| Card kind | Card Type code [App. E] | How the cardholder is usually verified | Notes |
|---|---|---|---|
| Credit | `020` | Signature, PIN or nothing [INDUSTRY] | Our main focus is Mastercard credit |
| PIN debit | `011` checking, `012` savings, `013` ACH | **PIN** (required on all debit transactions except the purchase reversal, §10.2.1.3) | Stricter rules (Module 13) |
| Signature debit | Sent with the **credit** code `020` (E78) | Signature | A debit card processed like credit |
| Fleet | `080` MasterCard fleet, `001` BUYPASS fleet, `059` Wright Express, `060` Voyager, and others | Driver or vehicle prompts, sometimes PIN | Company vehicles. Purchases may be restricted to fuel. |
| EBT | `073` food stamps, `074` cash benefits | PIN | Government benefits. **No stand-in** (§10.5.1.4) |
| Stored value / gift | `079` | – | Activate, recharge, balance merge and so on |

## 1.5 Where and how the card is used

| Situation | Transaction Types [App. G] | Example |
|---|---|---|
| Attended point of sale (a clerk is present) | `0` purchase, `3` authorization only | Shop counter |
| Customer-activated terminal (CAT), unattended | `4` purchase / completion, `5` authorization only | Pay at the pump |
| Mail or phone order (card not present) | `6` purchase, `B` authorization only, `C` reversal | Order by phone |

## 1.6 Single message vs dual message [INDUSTRY]

- **Dual message** (most credit): the authorization comes first, and the financial record (clearing) comes later. Example: Mastercard credit.
- **Single message** (most PIN debit): one message both authorizes and posts the money. Example: Interlink PIN debit.

**Why testers care:** follow-up rules are different. For example, ATL105 says a **debit completion can be processed only once and cannot be reversed** (§10.2.1.2), and a time-out reversal is **not supported for a debit completion** (§2.3.4).

## 1.7 Check yourself

1. Which player makes the final yes or no decision?
2. "Approved" means the merchant has been paid. True or false?
3. Which Transaction Type is an authorization at an unattended fuel pump?
4. A Mastercard sale at a shop counter is presented to Mastercard as preauthorization or final authorization?
5. Name one rule that is different for PIN debit.

<details>
<summary>Show answers</summary>

1. The issuer (the cardholder's bank).
2. False. Approval puts money on hold. The merchant is paid at settlement.
3. `5` – Customer-activated Authorization Only.
4. Final authorization (App. G).
5. Any one of: PIN is required (except the purchase reversal); manual entry is not allowed; a debit completion cannot be reversed; no TOR for a debit completion.

</details>

---

# Module 2 – Card data

## 2.1 The card number (PAN)

PAN means Primary Account Number, the long number on the card [INDUSTRY].

```
5 1 0 3 8 8 | 7 2 4 4 0 2 3 2 1 | 9
└── IIN ───┘ └── account part ──┘ └ check digit
```

- **IIN / BIN** (first 6 to 8 digits) tells you the brand and the issuer.
- The **account part** identifies the customer account.
- The **check digit** (last digit) catches typing mistakes (Luhn check, section 2.2).

| Brand [INDUSTRY] | Starts with | Usual length |
|---|---|---|
| Mastercard | 51–55 and 2221–2720 | 16 |
| Visa | 4 | 16 (13 and 19 also exist) |
| American Express | 34, 37 | 15 |
| Discover | 6011, 644–649, 65 | 16 to 19 |

**ATL105 note:** E2 does not list brand ranges. It refers to the *BUYPASS Platform IIN Reference Manual*. On a request, the Account Number can be up to 24 characters (non-TransArmor, E2).

**Test data rule [REPO]:** test card numbers are synthetic, but they must still pass the Luhn check and belong to the right brand. Never put real card numbers in reports.

## 2.2 Worked example – Luhn check

**Real file:** [TD-TC-000422.step1.purchase.json](../../test_data/TD-TC-000422.step1.purchase.json), card `5103887244023219`.

**Rule:** start from the right. Keep the last digit (the check digit) as it is. Double every second digit moving left. If a doubled number is 10 or more, add its two digits (for example 14 → 1 + 4 = 5). Add everything up. If the total ends in 0, the number is valid.

| Digit (left to right) | 5 | 1 | 0 | 3 | 8 | 8 | 7 | 2 | 4 | 4 | 0 | 2 | 3 | 2 | 1 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Double it? | yes | – | yes | – | yes | – | yes | – | yes | – | yes | – | yes | – | yes | check digit |
| Value to add | 1 (10) | 1 | 0 | 3 | 7 (16) | 8 | 5 (14) | 2 | 8 | 4 | 0 | 2 | 6 | 2 | 2 | 9 |

- Doubled digits: 1 + 0 + 7 + 5 + 8 + 0 + 6 + 2 = **29**
- Other digits: 1 + 3 + 8 + 2 + 4 + 2 + 2 + 9 = **31**
- Total: 29 + 31 = **60** → ends in 0 → **valid** ✅

If one digit is wrong, for example `5103887244023218`, the total becomes 59 and the check fails. That is how the check digit catches typos.

## 2.3 Expiry date formats – a common defect

| Where | Format | June 2030 is written | Source |
|---|---|---|---|
| Card keyed by hand, original transaction | `MMYY` | `0630` | E12 |
| Card-read track data (after `=`) | `YYMM` | `3006` | E12, [INDUSTRY] |
| Follow-on credit transactions: completion, reversal, time-out reversal, cancellation | `PAN=YYMM` only | `5103887244023219=3006` | §10.1.8.2 |

**Quick trick:** read the value both ways. A month must be 01 to 12.

| Value | Read as MMYY | Read as YYMM | Conclusion |
|---|---|---|---|
| `0630` | June 2030 ✅ | month 30 ❌ | It is MMYY |
| `3006` | month 30 ❌ | June 2030 ✅ | It is YYMM |
| `0131` | January 2031 ✅ | month 31 ❌ | It is MMYY |
| `0727` | July 2027 ✅ | month 27 ❌ | It is MMYY |
| `1211` | December 2011 | November 2012 | Both possible. Use the context. |

**Real example:** [TD-TC-000422.step2.reversal.json](../../test_data/TD-TC-000422.step2.reversal.json) is a reversal and sends `0630`. Read as YYMM it would be month 30, so it is in MMYY form. §10.1.8.2 says follow-on credit transactions carry `PAN=YYMM`, so we expect `3006`. Verdict: **REVIEW** (the spec says "should"; confirm with the SME how the host treats MMYY on a follow-on).

Other expiry facts:
- "For all authorizations, merchants must send a value even for expired cards." (E12)
- For debit and EBT, the device does not validate the expiry date (§10.2.1.1, §10.5.1.1).
- EBT keyed entry with no expiry date uses `1249` (§10.5.1.3).

## 2.4 Track 2 data – what comes after the `=`

When a card is read (swiped, or tapped/inserted where the chip provides track-2-style data), the **Account Number** is the part before `=` and the **Card Discretionary Block Data** is the part after `=` (E12). On the wire, the `=` takes the place of the Field Separator.

**Real example** from the [TC-002173 walkthrough](../TC-002172-2176/TC-002173_Step-by-Step_Check_Walkthrough.md): Card Discretionary Block Data = `29112010399689665712`

```
2911  201  0399689665712
│     │    └ discretionary data (issuer use)
│     └ service code
└ expiry, YYMM = November 2029
```

**Service code** [INDUSTRY], 3 digits:

| Digit | Value in example | Meaning |
|---|---|---|
| 1st | `2` | International card **with chip** (`1` = international magstripe-only card, `6` = national card with chip) |
| 2nd | `0` | Normal authorization |
| 3rd | `1` | No restrictions |

**Why it matters:** a service code starting with `2` or `6` says "this card has a chip". If such a card is swiped on a chip terminal without first trying the chip, that is a fallback risk signal (Module 12).

**Size limit:** Account Number + Card Discretionary Block Data together must not exceed 37 characters for Track 2 or 76 for Track 1 (non-TransArmor, E2 and E12).

## 2.5 How the card was read – POS Entry Mode (Segment 111, Table 005)

Table 005 is 3 digits: a **2-digit PAN entry mode** plus a **1-digit PIN entry capability** (App. J).

**PAN entry mode (digits 1–2):**

| Code | Meaning | Typical case |
|---|---|---|
| `00` | Unspecified | – |
| `01` | Manual / keyed | Clerk types the card number |
| `02` | Magnetic stripe, partial track data sent | Follow-ons of an original `90` |
| `04` | Bar code scan, or OCR read | – |
| `05` | Chip (contact) read | Card inserted |
| `07` | Contactless chip read | Card tapped |
| `10` | Credential on file | Saved card (credit brands only; not the first transaction) |
| `79` | Contact or contactless chip fallback to manual | Chip failed, card keyed |
| `80` | Chip card, unaltered track data read | Chip failed, card swiped (fallback) |
| `82` | Contactless mobile commerce device | Phone wallet |
| `86` | Dual interface: contactless chip to contact chip | – |
| `90` | Magnetic stripe, full track data sent | Normal swipe |
| `91` | Contactless magnetic stripe, track data sent | Tap returning magstripe data |
| `95` | Chip read, CVV data unreliable | – |

**PIN entry capability (digit 3):**

| Code | Meaning |
|---|---|
| `0` | Unspecified |
| `1` | Terminal can take a PIN (includes EMV contact and contactless) |
| `2` | Terminal cannot take a PIN |
| `3` | mPOS software-based PIN entry (Mastercard mobile POS only) |
| `6` | PIN pad not working |
| `8` | Contactless magnetic stripe reader on a terminal with **no** chip |

**Rule to remember (App. J note):** for EMV contact and contactless, the PIN digit is `1`, **never `8`**. Use `8` only when a contactless-magstripe reader is attached to a terminal with no chip capability.

**Decode practice:**

| Value | Meaning |
|---|---|
| `051` | Chip inserted; terminal can take a PIN |
| `071` | Contactless chip tap; terminal can take a PIN |
| `072` | Contactless chip tap; terminal cannot take a PIN |
| `901` | Full swipe; terminal can take a PIN |
| `918` | Contactless magstripe tap on a no-chip terminal |
| `018` | Keyed, on a no-chip terminal with a contactless-magstripe reader |
| `801` | Chip failed, then swiped (fallback); terminal can take a PIN |
| `101` | Credential on file; terminal can take a PIN |

**Lifecycle rule (App. J note 1):** follow-on transactions (voids, completions) use the **same** PAN entry mode as the original. One exception: if the original used `90`, follow-ons use `02`.

## 2.6 What the terminal can do – Terminal Capability (Segment 111, Table 031)

**Table 031 (App. I-20), 2 digits:**

| Code | Meaning |
|---|---|
| `00` | Unknown or unspecified |
| `01` | Terminal not used (e-commerce, in-app) |
| `02` | Magnetic stripe only (no contact or contactless chip) |
| `03` | Bar code |
| `04` | OCR |
| `05` | Contact chip (ICC) |
| `06` | Contactless chip only (no contact chip) |
| `07` | Contactless magnetic stripe only (no chip) |
| `09` | Terminal does not read card data |
| `12` | Hybrid: contact chip and contactless chip |

Rules: Table 031 must be sent on all transactions. *"Once certified, the respective terminal capability values do not change regardless of the POS Entry Mode."* (App. I-20)

**Consistency examples (Table 005 with Table 031):**

| Table 005 | Table 031 | OK? | Why |
|---|---|---|---|
| `051` | `12` | ✅ | Chip inserted on a hybrid chip terminal |
| `071` | `06` | ✅ | Contactless chip on a contactless-chip terminal |
| `051` | `06` | ❌ | `06` has no contact chip reader, so the card cannot be inserted |
| `018` | `07` | ✅ | Keyed on a contactless-magstripe-only terminal |
| `018` | `12` | ❌ | `8` says "no chip"; `12` says "has chips". Real defect: TC-001869 ([sample report](<../../sample/ATL105-TD-Validation-Findings-Explained 1.md>), Issue 1) |
| `801` | `02` | ❌ | Fallback `80` happens on a chip terminal; `02` means magstripe only |
| `058` | `12` | ❌ | PIN digit `8` is never valid for EMV |
| `911` | `07` | ❌ | A no-chip terminal with a contactless-magstripe reader must use PIN digit `8` → `918` |
| `051` | `00` | ⚠️ REVIEW | `00` is a valid code but says nothing. In TD-TC-000422 the chip data says the terminal has a contact chip reader (Module 10), so `05` or `12` is expected. |

## 2.7 Check yourself

1. Is `5137393830209148` Luhn-valid?
2. A keyed purchase sent `1032`. What should its credit reversal carry?
3. Decode `071`.
4. Table 005 `051` with Table 031 `07`. Is that OK?
5. Why can `0727` not be in YYMM format?

<details>
<summary>Show answers</summary>

1. Yes. Doubled digits give 1 + 6 + 6 + 6 + 6 + 4 + 9 + 8 = 46. The others give 1 + 7 + 9 + 8 + 0 + 0 + 1 + 8 = 34. Total 80, which ends in 0.
2. `3210` in YYMM form (§10.1.8.2). `1032` is October 2032 in MMYY form.
3. Contactless chip read; the terminal can take a PIN.
4. No. `07` means contactless magstripe only, with no chip, so a chip insert (`05`) is impossible.
5. The month would be `27`.

</details>

---

# Module 3 – Reading an ATL105 request

## 3.1 The shape of a request

```
Data Section 1              Data Section 2           Data Section 3 (optional segments)
ATL105 ▲ 03 ▲               100 ... ▲                111 ... ▲   130 ... ▲
│        └ Number of Segments (E63)
└ Message Format Version Identifier (E55): "ATL" format, version 1.05
```

- **Data Section 1:** `ATL105` (E55) and the Number of Segments (E63).
- **Data Section 2:** Segment 100. It is the only segment required on every financial request (§12.1).
- **Data Section 3:** zero, one or more other segments. An EMV request can carry 101, 102, 104, 111 and 130 (§11.8.1).
- A financial request can be at most **4,000 bytes** (§11.8.1).
- **Number of Segments** = N means "Segment 100 plus N − 1 other segments" (E63). Example: 100 + 111 + 130 → `03`.

**Segments you will meet:**

| Segment | Name | When | Section |
|---|---|---|---|
| 100 | Standard Message Data | Always, on financial requests | §12.1 |
| 101 | Fleet Data | Fleet card requests | §12.2 |
| 102 | Product Code Data | Product details. Fuel merchants must send it. | §12.3 |
| 105 | Totals Data | Totals request (has **no** Segment 100) | §12.6 |
| 111 | Variable Information Data | Tables such as 005 entry mode, 030 condition code, 031 capability, 004 CVV2 | §12.10 |
| 112 | Additional Information Data | **Response** side: balance, AVS and CVV results, and more | §12.11 |
| 130 | EMV Request Data | Chip and contactless chip requests | §12.20 |
| 131 | EMV Response Data | Chip data in the response | §12.21 |

## 3.2 JSON in the repo vs the message on the wire

Our test data is JSON so that people can read it. On the wire, the same message is one long string of fields separated by `▲`.

**Real file:** [TD-TC-000422.step1.purchase.json](../../test_data/TD-TC-000422.step1.purchase.json), Segment 100:

```json
"SegmentType": "100",
"SegmentLength": "081",
"InformationByte": "0",
"TerminalIdentifier": "QKWM208613766679768592",
"PromptCode": { "TransactionType": "0", "CardType": "020" },
"AccountNumber": "5103887244023219",
"CardDiscretionaryBlockData": "0630",
"EncryptedPINBlockData": "",
"PumpLaneNumber": "",
"FuelPurchaseAmount": "",
"NonfuelAmount": "1500",
"TaxAmount": "",
"CashAmount": "",
"SequenceNumber": "000001",
"ApprovalNumber": "",
"LocalDateandLocalTime": "",
"PartialApprovalIndicator": "1"
```

The same Segment 100 on the wire:

```
100▲081▲0▲QKWM208613766679768592▲0020▲5103887244023219▲0630▲▲▲▲1500▲▲▲000001▲▲▲1▲
```

Points to notice:
- Every empty field still has its `▲`. That is why you see `▲▲▲▲` after `0630`.
- The JSON splits the Prompt Code into two parts. On the wire it is one 4-character value: `0020`.
- When the card number comes from track data, `=` replaces the `▲` between the Account Number and the Card Discretionary Block Data (E12). It is still one character.
- Lengths are counted on the wire version, not on the JSON (Module 4).

## 3.3 Segment 100, field by field

Example values are from [TD-TC-000422.step1.purchase.json](../../test_data/TD-TC-000422.step1.purchase.json).

| # | Element | Name | Max length | R/O/C | Plain meaning | Example | Common mistakes |
|---|---|---|---|---|---|---|---|
| 1 | E85 | Segment Type | 3 | R | Always `100` | `100` | – |
| 2 | E84 | Segment Length | 3 | R | All characters plus all separators in this segment | `081` | Wrong count (Module 4) |
| 3 | E44 | Information Byte | 1 | R | `0` single message, `1` multi-message, `?` download | `0` | – |
| 4 | E102 | Terminal Identifier | 22 | R | Device type, ANSI state code, merchant number, device number | `QKWM208613766679768592` | Random IDs; invalid state code (section 3.8) |
| 5 | E78 | Prompt Code | 4 | R | Transaction Type + Card Type | `0020` | Does not match the test case title |
| 6 | E2 | Account Number | 24 (request) | R | Card number (or token) | `5103887244023219` | Fails Luhn; wrong brand range |
| 7 | E12 | Card Discretionary Block Data | 51 | C | Expiry date (and track data when read) | `0630` | MMYY sent where YYMM is needed |
| 8 | E33 | Encrypted PIN Block Data | 36 | C | DUKPT key serial number + PIN block | empty | Empty on PIN debit |
| 9 | E79 | Pump/Lane Number | 2 | C | Pump or lane. Required on all fuel transactions. | empty | Missing on fuel |
| 10 | E41 | Fuel Purchase Amount | 8 (7 if not Amex) | C | Total for fuel | empty | Fuel put in Nonfuel |
| 11 | E58 | Nonfuel Amount | 8 (7 if not Amex) | C | Total for goods that are not fuel, tax or cash | `1500` | 8 digits on Mastercard |
| 12 | E99 | Tax Amount | 8 | C | Total tax | empty | – |
| 13 | E17 | Cash Amount | 8 | C | Cash back | empty | Not matching chip tag `9F03` |
| 14 | E86 | Sequence Number | 6 | R | The transaction's ID for its whole life | `000001` | Changed on a reversal |
| 15 | E5 | Approval Number | 6 | C | From the original response. Used on follow-ons. | empty | Sent on a **new** purchase |
| 16 | E49 | Local Date and Local Time | 10 | C | `MMDDYYHHMM` of the preauthorized transaction. Sent on capture/completion; should also be sent on a TOR. | empty | Missing on completion |
| 17 | E121 | Partial Approval Indicator | 1 | R | `0` not supported, `1` supported, `5` balance only (Amex prepaid) | `1` | – |

Because field 17 is **required**, Segment 100 always carries all 17 fields and therefore exactly **17 separators**. (§12.1 says unneeded trailing fields should not be sent, but field 17 is always needed.)

## 3.4 Prompt Code (E78) – what is happening, with which card

```
Financial transaction:  Prompt Code = Transaction Type (1 character, App. G) + Card Type (3 characters, App. E)
Special transaction:    Prompt Code = 3-character special code (App. E), for example 990 = totals
```

**Transaction Types (App. G):**

| Code | Name | Plain meaning |
|---|---|---|
| `0` | POS Purchase/Capture | Normal sale at a counter, or the completion of an earlier authorization |
| `3` | POS Authorization Only | Hold money, no capture yet |
| `4` | Customer-activated Purchase/Capture | Sale or completion at an unattended device such as a pump |
| `5` | Customer-activated Authorization Only | Hold at an unattended device |
| `6` | Mail/Phone Purchase | Card-not-present sale |
| `7` | Merchandise Return | Refund |
| `8` | Purchase Reversal | Void or undo a purchase |
| `9` | Special Transactions | Totals, downloads, communications test, e-mail. Not financial. |
| `A` | Account Verification | Check the card, no amount |
| `B` | Mail/Phone Authorization Only | Card-not-present hold |
| `C` | Mail/Phone Reversal | Undo a mail/phone transaction |
| `D` | RBC Loyalty Lookup | Loyalty number for an RBC card |
| `E` | Balance Inquiry | Credit, EBT cash benefits, stored value |
| `K`, `L`, `M`, `N`, `Q` | Stored value functions | Activate, deactivate, merge, replace, recharge |
| `S` | Cancellation | Cancel a stored value card, or a credit or debit **authorization only** |
| `T` | Token Registration | TransArmor token registration |
| `U` | Void of a Merchandise Return | Undo a refund |
| `V` | Loyalty advice | Loyalty functions |
| `Z` | Time-out Reversal (TOR) | Undo a transaction whose answer never arrived |

**Decode examples:**

| Prompt Code | Meaning |
|---|---|
| `0020` | POS purchase, credit |
| `3020` | POS authorization only, credit |
| `4020` | Customer-activated purchase or completion (for example, pump), credit |
| `5020` | Customer-activated authorization only, credit |
| `7020` | Merchandise return, credit |
| `8020` | Purchase reversal, credit |
| `S020` | Cancellation (for example, of a credit authorization only) |
| `U020` | Void of a merchandise return, credit |
| `Z020` | Time-out reversal, credit |
| `0011` | POS purchase, debit (checking account) |
| `0080` | POS purchase, MasterCard fleet |
| `8080` | Purchase reversal, MasterCard fleet |
| `E074` | Balance inquiry, EBT cash benefits |
| `990` | Totals request (special, 3 characters) |
| `900` | Communications status (special, 3 characters) |

**Watch out:**
- The test case title must agree with the Prompt Code. A "reversal" test that sends `0020` is a defect.
- To release an **authorization-only** hold, use `S` (cancellation). Do not use `Z` or `8` (§2.3.4, §10.1.2.2).
- Signature debit is sent with a **credit** Prompt Code, not a debit one (E78).
- A Prompt Code starting with `9` is a special transaction, not a financial one (App. G).

## 3.5 Amounts

| Rule | Source |
|---|---|
| Two decimal places are implied: `1500` = $15.00 | E41, E58 |
| Request amounts are **variable length**; no leading zeros are needed | E41, E58 |
| Maximum **7 digits** for all card types except American Express, which allows 8. So the Mastercard maximum is `9999999` = $99,999.99 | E41, E58 |
| The response Approved Amount is **fixed 9 digits, zero-filled**, for example `000001500` | E6 |
| Fuel goes in E41, goods in E58, tax in E99, cash back in E17 | §12.1 |
| If Segment 102 is sent, its product amounts must add up to E41 + E58 + E99 + E17 | §12.3 |

| Real amount | Field value | OK for Mastercard? |
|---|---|---|
| $0.99 | `99` | ✅ |
| $15.00 | `1500` | ✅ |
| $1,234.56 | `123456` | ✅ |
| $99,999.99 | `9999999` | ✅ (7 digits, the maximum) |
| $123,456.78 | `12345678` | ❌ 8 digits (American Express only) |
| Response says `000001000` | Next request sends `1000` | Remove the leading zeros |

**Illustrative:** fuel $42.50, a snack $3.99 and tax $0.32 → Fuel Purchase Amount `4250`, Nonfuel Amount `399`, Tax Amount `32`.

## 3.6 Sequence Number (E86)

The Sequence Number is the transaction's ID **for its whole life**. It is 6 digits, `000001` to `999999`.

| Situation | Sequence Number | Why |
|---|---|---|
| New purchase | New, for example `000001` | Each new financial transaction gets a new number (§2.3.1) |
| Reversal of that purchase | **Same**: `000001` | E86 |
| Time-out reversal (TOR) | **Same** as the timed-out transaction | E86, §2.3.1 |
| TOR retry | **Same** | It still refers to the same original |
| Completion of an authorization only | **Same** as the authorization | E86 |
| Cancellation of an authorization only | **Same** | §10.1.2.2 |
| Second payment in a split tender | **New**, for example `000002` | It is a new transaction |
| Next sale after a TOR | **New** | §2.3.1 |
| Merchandise return | **New** | It is a new transaction |

The host matches a request to its response using the **Sequence Number, Account Number and dollar amount** (§2.3.1).

## 3.7 Approval Number (E5)

- 6 alphanumeric characters, space-filled. It comes from the host's response.
- **Empty** on a new purchase.
- **Required** on reversals, "for matching information to the original purchase" (E5).
- On an authorization-only reversal (`S`), it must be present and **identical** to the original (E5, §10.1.2.2).
- ⚠️ E5 also says: *"If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization."* This is how completions work. It also means that an Approval Number on a **new** purchase (for example, the second payment of a split tender) is a serious defect: the host would not ask the issuer.

## 3.8 Terminal Identifier (E102)

```
QK  WM  208613766679768  592
│   │   │                └ Device Number (3 characters, assigned by BUYPASS)
│   │   └ BUYPASS Merchant Number (6 to 15 characters)
│   └ State Code, positions 3–4: the ANSI numeric code from App. D
└ Device Type (2 characters, assigned by BUYPASS)
```

- Maximum 22 characters. *"The Terminal Identifier must be assigned by and set up at BUYPASS."* (E102)
- Positions 3–4 use the **ANSI numeric** state code, not the 2-letter code. Examples from App. D: Georgia `13`, New Jersey `34`, Texas `48`, Yukon `72`.

| Terminal ID | Positions 3–4 | Verdict |
|---|---|---|
| `1234567890123` (App. B example) | `34` = New Jersey | ✅ format: device type `12`, state `34`, merchant `567890`, device `123` |
| `QKWM208613766679768592` (real file TD-TC-000422) | `WM`: letters, not an ANSI code | ❌ FAIL (E102, App. D). The generator made up the ID. |
| `JX72948216050257001` (TC-002173) | `72` = Yukon, Canada | ⚠️ Conflicts with the US country code `0840` in the chip data |

## 3.9 Segment 111 – Variable Information Data

**Structure (§12.10):** `111▲` + length + `▲`, then a list of tables. Each table is `[Table ID, 3][Length, 3][Data]`. There are **no separators between tables**, and one `▲` after the last table.

**Real file** (TD-TC-000422), with spaces added only for reading:

```
111 ▲ 026 ▲ 005 003 051  031 002 00 ▲
            │   │   │    │   │   └ data: 00 (unknown capability)
            │   │   │    │   └ length 2
            │   │   │    └ Table 031 Terminal Capability
            │   │   └ data: 051 (chip read, PIN capable)
            │   └ length 3
            └ Table 005 POS Entry Mode
```

**Tables you will meet:**

| Table | Name | Data length | Required? | Source |
|---|---|---|---|---|
| 004 | Card verification value (CVV2, CVC2, CID) | Variable | When collected | App. I |
| 005 | POS Entry Mode | 3 | All transactions | App. I, App. J |
| 006 | Currency Code | 3 | Default `840` (US) | App. I |
| 007 | SIC (industry type) | 4 to 6 | – | App. I |
| 030 | POS Condition Code | 10 | **All EMV, all internet-based and all credential-on-file transactions** | App. I-19, App. Q |
| 031 | Terminal Capability | 2 | All transactions | App. I-20 |

Table 030 layout (App. I-19): positions 1–2 terminal class, 4–7 presentation data, 8 security condition, 9–10 terminal type. Valid values are in App. Q.

⚠️ **Real defect:** TD-TC-000422 is an EMV chip purchase, but Segment 111 has no Table 030. That is a **FAIL**. The same pattern was found in Interlink testing (defect D-08 in the [Interlink defect log](../../Interlink%20Debit/Manual%20Validation%20Report/Consolidated_Defect_Log.md)).

## 3.10 Segment 130 – EMV Request Data

Values from TD-TC-000422 step 1:

| Field | Element | Max length | R/O/C | Meaning | Value | Check |
|---|---|---|---|---|---|---|
| 1 | E85 Segment Type | 3 | R | `130` | `130` | ✅ |
| 2 | E84 Segment Length | **4** | R | Segment 130 uses 4 digits | `0190` | ✅ (Module 4) |
| 3 | E187 CA Public Key File Checksum | 25 | O | Checksum of the chip key file in use | 25 characters | ✅ |
| 4 | E188 EMV Card Sequence Number | 3 | C | Fixed 3, zero-padded; from chip tag `5F34`; three spaces if the card has no `5F34` | `25` | ❌ must be `001` |
| 5 | E189 EMV Chip Data Length | 3 | R | Number of bytes in field 6 | `147` | ✅ |
| 6 | E190 EMV Chip Data | 999 | R | Binary TLV data from the card–terminal interface | 294 hex characters = 147 bytes | See Module 10 |
| 7–9 | E191, E192, E118 EMV Additional Information section | Variable | R inside the section | For example `001` + `006` + `EMVYES` | not present | ⚠️ REVIEW: ask the SME whether at least one section is mandatory |

Two rules to remember:
- Segment 130 *"always appears in Data Section No. 3 of an EMV Financial Transaction Request"* (§12.20).
- *"EMV data is not required on Reversal transactions."* (§10.14.2.4) So a reversal without Segment 130 is fine.

Segments 101, 102 and 105 are covered in Modules 8 and 9.

## 3.11 Check yourself

1. What does Number of Segments `04` mean?
2. Which segment is required on every financial request?
3. On the wire, what replaces `▲` between the Account Number and the Card Discretionary Block Data when the card is swiped?
4. Decode `Z020`, `7020`, `4080` and `990`.
5. Is `12345678` a valid Nonfuel Amount for a Mastercard? For an American Express card?
6. An EMV purchase has Segment 111 Tables 005 and 031 only. What is missing?
7. Why is an Approval Number on a split-tender payment a serious defect?

<details>
<summary>Show answers</summary>

1. Segment 100 plus 3 other segments.
2. Segment 100.
3. `=` for Track 2 (`^` for Track 1).
4. `Z020` TOR, credit. `7020` merchandise return, credit. `4080` customer-activated purchase or completion, MasterCard fleet. `990` totals request.
5. Mastercard: no, 8 digits (maximum 7). American Express: yes (maximum 8).
6. Table 030, POS Condition Code. It is required for all EMV transactions.
7. E5: a purchase with an Approval Number is treated as preauthorized, so BUYPASS does not ask the issuer.

</details>

---

# Module 4 – Counting segment lengths

Wrong segment lengths are the most common defect in AI-generated test data. This module teaches a method you can repeat on any segment.

## 4.1 The rule

> **Segment Length = every character in every field of the segment (including the Segment Type and the Segment Length field itself) + every Field Separator (and in Segment 102, every `\` delimiter).** Empty fields still have their separator. (E84, §12.1)

E84 also says the length has **4 digits only** for segments 103, 114, 115, 118, 120, 130 and 131. All other segments use 3 digits.

## 4.2 Separator rules by segment

| Segment | Where the separators go | Length digits | Source |
|---|---|---|---|
| 100 | One `▲` after each of the 17 fields | 3 | §12.1 |
| 101 | One `▲` after each field, including empty ones. Whether empty trailing fields are sent is unclear (see Module 9). | 3 | §12.2 |
| 102 | `▲` after Segment Type, after Segment Length and after the last Product Amount. `\` after Quantity, after Unit Price and after a Product Amount that is not the last one. Nothing between Service Level, Number of Products, Product Code and Unit of Measure. | 3 | §12.3 |
| 105 | `▲` after each of fields 1–14. No separators inside the card totals (fields 15–17). | 3 | §12.6 |
| 111 | `▲` after Segment Type, after Segment Length and one `▲` after the last table. None between tables. | 3 | §12.10 |
| 130 | `▲` after each of fields 1–6 (the one after field 6 sits between field 6 and the EMV Additional Information section). One more `▲` after the last EMV Additional Information section, if any. Chip data is counted in **bytes**. | **4** | §12.20 |

## 4.3 The method in 5 steps

1. List every field of the segment in spec order. Use the segment table in Chapter 12.
2. Write down the number of characters in each value. Empty = 0. **Tip:** select a value in VS Code; the status bar shows "*n* selected".
3. Add them up. Remember to include the Segment Type (3) and the Segment Length field itself (3, or 4 for Segment 130).
4. Add the separators and delimiters, using that segment's rule.
5. Compare with the declared value. Write it with leading zeros (3 or 4 digits).

## 4.4 Worked example A – Segment 100 of a purchase

**Real file:** [TD-TC-000422.step1.purchase.json](../../test_data/TD-TC-000422.step1.purchase.json), declared `081`.

| # | Field | Value | Characters |
|---|---|---|---|
| 1 | Segment Type | `100` | 3 |
| 2 | Segment Length | `081` | 3 |
| 3 | Information Byte | `0` | 1 |
| 4 | Terminal Identifier | `QKWM208613766679768592` | 22 |
| 5 | Prompt Code | `0020` | 4 |
| 6 | Account Number | `5103887244023219` | 16 |
| 7 | Card Discretionary Block Data | `0630` | 4 |
| 8 | Encrypted PIN Block Data | empty | 0 |
| 9 | Pump/Lane Number | empty | 0 |
| 10 | Fuel Purchase Amount | empty | 0 |
| 11 | Nonfuel Amount | `1500` | 4 |
| 12 | Tax Amount | empty | 0 |
| 13 | Cash Amount | empty | 0 |
| 14 | Sequence Number | `000001` | 6 |
| 15 | Approval Number | empty | 0 |
| 16 | Local Date and Local Time | empty | 0 |
| 17 | Partial Approval Indicator | `1` | 1 |
| | **Characters** | | **64** |
| | **Separators** (one per field) | | **17** |
| | **Total** | | **81 → `081` ✅** |

## 4.5 Worked example B – the reversal (range method)

**Real file:** [TD-TC-000422.step2.reversal.json](../../test_data/TD-TC-000422.step2.reversal.json), declared `091`.

The reversal contains two placeholders: `<NonfuelAmount from step 1 response>` and `<ApprovalNumber from step 1 response>`. We cannot count a placeholder, but we can work out the **smallest and largest possible** length.

| Part | Minimum | Maximum | Why |
|---|---|---|---|
| All fields except amount and Approval Number | 60 | 60 | Same as step 1 (64) without the 4-digit amount |
| Approval Number | 6 | 6 | Always 6 characters (E5) |
| Amount = the approved amount, $0.01 to $15.00 | 1 | 4 | A reversal carries the approved amount (§10.1.2.1); it cannot exceed the $15.00 sale |
| Separators | 17 | 17 | Segment 100 rule |
| **Total** | **84** | **87** | |

The declared `091` is outside `084`–`087`. **FAIL.** If the sale was approved in full ($15.00), the expected value is `087`.

Extra check: `091` would need 74 characters of data. That is 4 more than the maximum, which means an 8-digit amount. Mastercard allows at most 7 digits, so `091` is impossible for **any** Mastercard reversal like this one. The largest possible is `090`.

## 4.6 Worked example C – Segment 111, before and after a fix

**Real file** (TD-TC-000422), declared `026`:

| Part | Characters |
|---|---|
| `111` + `▲` + `026` + `▲` | 3 + 1 + 3 + 1 = 8 |
| Table 005: `005` + `003` + `051` | 9 |
| Table 031: `031` + `002` + `00` | 8 |
| Final `▲` | 1 |
| **Total** | **26 → `026` ✅** |

**After adding the missing Table 030** (`030` + `010` + a 10-digit code = 16 characters), the length becomes 26 + 16 = **42 → `042`**.

## 4.7 Worked example D – Segment 130, before and after a fix

**Real file** (TD-TC-000422), declared `0190`:

| Part | Characters |
|---|---|
| Segment Type `130` | 3 |
| Segment Length `0190` | 4 |
| CA Public Key File Checksum | 25 |
| EMV Card Sequence Number `25` | 2 |
| EMV Chip Data Length `147` | 3 |
| EMV Chip Data (counted in **bytes**, not hex characters) | 147 |
| Separators after fields 1–6 | 6 |
| **Total** | **190 → `0190` ✅** for the data as it is |

**After fixing E188** from `25` to `001` (+1 character), the length becomes **191 → `0191`**.

If an EMV Additional Information section `001` + `006` + `EMVYES` (12 characters) is added, add 12 + 1 separator: 191 + 13 = **204 → `0204`**. That is the same result as the corrected TC-002173 in its [walkthrough](../TC-002172-2176/TC-002173_Step-by-Step_Check_Walkthrough.md).

## 4.8 Worked example E – Segment 102 from the spec's own example

**ATL105 App. B** (fuel and cigarettes), declared `049`. Spaces added for reading:

```
102 ▲ 049 ▲ S 02 001 G 34170 \ 31199 \ 500 \ 411 U 010 \ 2179 \ 1790 ▲
```

| Part | Characters |
|---|---|
| `102` `▲` `049` `▲` | 3 + 1 + 3 + 1 = 8 |
| Service Level `S` + Number of Products `02` | 1 + 2 = 3 |
| Product 1: `001` `G` `34170` `\` `31199` `\` `500` `\` | 3 + 1 + 5 + 1 + 5 + 1 + 3 + 1 = 20 |
| Product 2: `411` `U` `010` `\` `2179` `\` `1790` `▲` | 3 + 1 + 3 + 1 + 4 + 1 + 4 + 1 = 18 |
| **Total** | **8 + 3 + 20 + 18 = 49 → `049` ✅** |

## 4.9 Worked example F – Segment 102 with a real defect

**TC-002173** (from the [walkthrough](../TC-002172-2176/TC-002173_Step-by-Step_Check_Walkthrough.md)), declared `033`:

```
102 ▲ 029 ▲ F 01 400 U 01 \ 21500 \ 1500 ▲
```

8 (type, length, 2 separators) + 3 (`F`, `01`) + 3 + 1 + 2 + 1 + 5 + 1 + 4 + 1 = **29**. The declared `033` added 4 extra separators. **FAIL (FL-02).**

## 4.10 Worked example G – a split tender with placeholders

**Real file:** [TD-TC-000421.step2.split-tender.json](../../test_data/TD-TC-000421.step2.split-tender.json), declared `091`.

The second payment in a split tender is a **new purchase** for the remaining balance. So it must have **no** Approval Number (E5), and its amount is the remaining balance, $0.01 to $14.99.

| Part | Minimum | Maximum |
|---|---|---|
| All fields except amount and Approval Number | 60 | 60 |
| Approval Number (must be empty) | 0 | 0 |
| Remaining amount, 1 to 4 digits | 1 | 4 |
| Separators | 17 | 17 |
| **Total** | **78** | **81** |

Declared `091` → **FAIL**. The full review of this test case is in Module 14.

## 4.11 Advanced challenge – check the spec's own example

Count Segment 100 in the official **App. B** POS Purchase Example:

```
100▲078▲0▲1234567890123▲020▲12341234567890123456▲1200▲▲01▲500▲1790▲97▲▲000001▲▲▲1▲
```

| Field | Value | Characters |
|---|---|---|
| Segment Type, Segment Length, Information Byte | `100`, `078`, `0` | 7 |
| Terminal Identifier | `1234567890123` | 13 |
| Prompt Code | `020` | 3 |
| Account Number | `12341234567890123456` | 20 |
| Card Discretionary Block Data | `1200` | 4 |
| PIN block | empty | 0 |
| Pump/Lane, Fuel, Nonfuel, Tax | `01`, `500`, `1790`, `97` | 11 |
| Cash | empty | 0 |
| Sequence Number | `000001` | 6 |
| Approval Number, Local Date/Time | empty | 0 |
| Partial Approval Indicator | `1` | 1 |
| **Characters** | | **65** |
| **Separators** | | **17** |
| **Total** | | **82** |

Our count is **82**, but the example prints `078`. The example also shows a 3-character Prompt Code (`020`) for a financial transaction, while E78 says financial transactions use 4 characters (`0020`).

**Lesson:** examples in a spec are illustrations. The **rules** (§12.1, E84, E78) are the oracle. When an example disagrees with a rule, record it and ask the SME. Never copy a value from an example without counting it yourself.

## 4.12 Common counting mistakes

| Mistake | Example |
|---|---|
| Forgetting the separators of empty fields | Counting Segment 100 with 7 separators instead of 17 |
| Counting chip data in hex characters instead of bytes | 294 instead of 147 |
| Adding separators between Segment 111 tables or between Segment 102 product fields | TC-002173 FL-02 (`033` instead of `029`) |
| Forgetting the Segment Type and the Segment Length field | Result is 6 too small |
| Counting a placeholder sentence as if it were the value | Lengths like `091` built from fake 8-digit amounts |
| Using 3 digits for Segment 130 | `190` instead of `0190` |
| Not recounting after fixing another field | Fixing E188 adds 1 to Segment 130 |

## 4.13 Check yourself

1. Count Segment 100 with: Terminal ID `JX72948216050257001` (19 characters), Prompt Code `0020`, card `5560921480341757`, card data `2911`, Nonfuel Amount `2500`, Sequence Number `021731`, Partial Approval Indicator `1`, all other fields empty.
2. Same as question 1, but it is now the reversal: add Approval Number `A1B2C3`, same amount.
3. Count Segment 111 with Table 005 `051`, Table 030 (10 digits) and Table 031 `12`.
4. Count Segment 102 for one fuel line: Service Level `S`, 1 product, code `001`, unit `G`, Quantity `312500` (12.500 gallons), Unit Price `33400` ($3.400), Product Amount `4250`.
5. Count Segment 130 with: checksum of 25 characters, E188 `001`, chip data length `147`, chip data of 147 bytes, no EMV Additional Information section.

<details>
<summary>Show answers</summary>

1. 3 + 3 + 1 + 19 + 4 + 16 + 4 + 4 + 6 + 1 = 61 characters. 61 + 17 = **78 → `078`**.
2. 61 + 6 = 67. 67 + 17 = **84 → `084`**.
3. 8 (type, length, 2 separators) + 9 (Table 005) + 16 (Table 030) + 8 (Table 031) + 1 (final separator) = **42 → `042`**.
4. `102▲033▲` = 8, then `S` 1 + `01` 2 + `001` 3 + `G` 1 + `312500` 6 + `\` 1 + `33400` 5 + `\` 1 + `4250` 4 + `▲` 1 = 25. Total **33 → `033`**.
5. 3 + 4 + 25 + 3 + 3 + 147 = 185, plus 6 separators = **191 → `0191`**.

</details>

---

# Module 5 – Transaction flows

Most test cases are not one message but a **chain**: purchase then reversal, authorization then completion, and so on. This module shows each chain and the fields that link the steps.

## 5.1 The linking rules on one page

| Flow | Step 1 | Step 2 | Sequence Number | Approval Number | Amount in step 2 |
|---|---|---|---|---|---|
| Purchase → reversal | `0020` | `8020` | Same | From the step 1 response | Approved amount (§10.1.2.1) |
| Purchase → TOR | `0020` (no answer) | `Z020` | Same | Empty (no response was received) | Original requested amount (§10.1.2.1) |
| Authorization only → completion | `3020` or `5020` | `0020` or `4020` | Same (E86) | From the authorization response (E5) | Final amount |
| Authorization only → cancellation | `3020` | `S020` | Same (§10.1.2.2) | Identical to the original (§10.1.2.2) | – |
| Partial approval → split tender | `0020` (response `F`) | `0020`, another card or tender | **New** | **Empty** (E5) | Remaining balance |
| TOR → next sale | `Z020` | `0020` | **New** for the sale | Empty | New amount |
| Return → void of return | `7020` | `U020` | Follow-on of the return (confirm the linking fields with the SME) | – | – |

Also keep the same: **Terminal ID** (same device), **Account Number**, and **POS Entry Mode** (App. J note 1).

## 5.2 Flow A – Purchase → reversal (real files)

**Files:** [TD-TC-000422.step1.purchase.json](../../test_data/TD-TC-000422.step1.purchase.json) and [TD-TC-000422.step2.reversal.json](../../test_data/TD-TC-000422.step2.reversal.json)

| Check | Step 1 | Step 2 | Result |
|---|---|---|---|
| Prompt Code | `0020` | `8020` | ✅ |
| Terminal ID, card, Sequence Number | same | same | ✅ |
| Segment 130 | present | absent; Number of Segments `02` | ✅ EMV data is not required on reversals |
| Table 005 | `051` | `051` | ✅ same entry mode |
| Amount | `1500` | placeholder | ⚠️ BLOCKED until run time. Wording is also wrong: the response has no "Nonfuel Amount"; the value comes from **Approved Amount (E6)** |
| Approval Number | empty | placeholder | ⚠️ BLOCKED until run time |
| Card data | `0630` | `0630` | ⚠️ REVIEW: follow-on should be YYMM `3006` (§10.1.8.2) |
| Segment Length | `081` ✅ | `091` | ❌ must be `084`–`087` (Module 4.5) |

**What step 2 should look like** (illustrative, assuming the step 1 response was `0`, Approved Amount `000001500`, Approval Number `123456`):

```json
"SegmentLength": "087",
"PromptCode": { "TransactionType": "8", "CardType": "020" },
"AccountNumber": "5103887244023219",
"CardDiscretionaryBlockData": "3006",
"NonfuelAmount": "1500",
"SequenceNumber": "000001",
"ApprovalNumber": "123456"
```

## 5.3 Flow B – Pay at the pump: authorization only → completion (illustrative)

**Story:** a customer pays at pump 4 with a Mastercard credit card. The controller asks for $100.00 first.

**Step 1 – Authorization only (customer-activated)**

| Field | Value | Why |
|---|---|---|
| Prompt Code | `5020` | `5` CAT authorization only + `020` credit |
| Amount | `10000` | $100.00 preauthorization amount. The controller also sends the expected fuel type and price per gallon (§8.1.3). |
| Pump/Lane Number | `04` | Required on all fuel transactions (E79) |
| Sequence Number | `000101` | New transaction |
| Partial Approval Indicator | `1` | The station supports partial approval |

**Response:** `2` (approved, authorization only), Approved Amount `000010000`, Approval Number `A1B2C3`.
If the card has only $75.00 available: Response Code `F`, Approved Amount `000007500`. *"If the transaction is run from an AFP device, the pump should be set to pump the Approved Amount—not the requested amount."* (E6)

**Step 2 – Fuelling.** The customer pumps 12.500 gallons at $3.400 = **$42.50**.

**Step 3 – Completion** (credit completions must be sent within 55 minutes; debit and stored value within 15 minutes, §8.1.3)

| Field | Value | Why |
|---|---|---|
| Prompt Code | `4020` | `4` CAT purchase/capture = completion |
| Fuel Purchase Amount | `4250` | Actual amount (E41) |
| Approval Number | `A1B2C3` | From step 1. Makes this a preauthorized completion (E5). |
| Sequence Number | `000101` | Same as the authorization (E86) |
| Local Date and Local Time | `1105261432` | `MMDDYYHHMM` of the preauthorized transaction (E49) |
| Card data | `PAN=YYMM` | Follow-on credit transaction (§10.1.8.2) |
| Segment 102 | `102▲033▲S01001G312500\33400\4250▲` | Fuel product first; product amounts add up to the fuel amount |

For Mastercard, both steps are presented as **preauthorization** (App. G).

## 5.4 Flow C – Partial approval → split tender (illustrative)

**Story:** the sale is $15.00. Card 1 has only $10.00 available.

```mermaid
sequenceDiagram
    participant T as Terminal
    participant B as BUYPASS host
    T->>B: Purchase 0020, amount 1500, sequence 000001, Partial Approval Indicator 1
    B-->>T: Response F, Approved Amount 000001000, Approval Number 654321
    Note over T: Remaining balance = 1500 - 1000 = 500
    T->>B: Purchase 0020 with card 2, amount 500, sequence 000002, no Approval Number
    B-->>T: Response 0, Approved Amount 000000500
```

Rules (§10.1.2.1):
- Partial approval only happens if the request sent Partial Approval Indicator `1` (E121).
- The response has Response Code `F` and the smaller amount in Approved Amount (E6). The card balance, if the issuer returns it, is in Segment 112.
- *"The POS device must prompt for payment of the remaining balance due on the sale."*
- Partial approval is supported for POS purchase, POS authorization only and CAT authorization only (credit).

**What if the customer cancels?**

| Action | Amount | Sequence | Approval Number |
|---|---|---|---|
| Reverse card 1 (partially approved) | `1000`, the **approved** amount. Partial reversals are not supported. | `000001` | `654321` |
| Reverse card 2 | `500` | `000002` | Card 2's approval number |
| If card 1's response had never arrived (TOR) | `1500`, the **requested** amount | `000001` | Empty |

## 5.5 Flow D – Authorization only → cancellation (illustrative)

**Story:** a POS authorization only for $200.00 (`3020`, sequence `000050`, response `2`, Approval Number `XY7890`). The customer changes their mind.

| Field | Value | Rule |
|---|---|---|
| Prompt Code | `S020` | Transaction Type `S` = cancellation (§10.1.2.2) |
| Approval Number | `XY7890` | Must be present and identical (§10.1.2.2) |
| Sequence Number | `000050` | Must be present and identical (§10.1.2.2) |
| Timing | Within 24 hours (card present) or 72 hours (card absent) | §10.1.2.2 |

Do not use a TOR to release an authorization-only hold. *"To remove the hold on an authorization only transaction, the device must send a cancellation transaction instead of a TOR."* (§2.3.4)

## 5.6 Flow E – Return → void of return

- A **merchandise return** (`7020`) is a new transaction: new Sequence Number, no Approval Number. **Real file:** [TD-TC-000433.step2.return.json](../../test_data/TD-TC-000433.step2.return.json) uses Sequence Number `000002` ✅.
- A **void of a merchandise return** (`U020`) undoes the refund. It is a follow-on of the return.
- Mastercard presents both as **final authorization** (App. G).

## 5.7 Flow F – Restaurant tips: terminal capture (§8.2)

1. The card is authorized as **POS authorization only** (`3020`) for the bill, for example $50.00.
2. The tip ($10.00) is added **offline** at the terminal.
3. When the batch closes, each sale is uploaded as a **POS purchase/capture** (`0020`) for $60.00, **with the original Approval Number**.
4. After a successful upload, the terminal sends a totals request `999999` (shift read and reset).
5. If the connection breaks during upload, normal TOR logic applies to sent transactions that were not acknowledged.

Restaurant debit, EBT and gift sales are host capture: the tip is asked for at the time of sale and cannot be adjusted later (§8.2).

## 5.8 Check yourself

1. A purchase has sequence `000417`. What sequence does its reversal use? What about the next new sale?
2. A $40.00 purchase is partially approved for $25.00. What is the remaining balance? What amount goes in a reversal of this purchase? What amount goes in a TOR of it?
3. Which Prompt Code releases a $200.00 hotel authorization-only hold?
4. Why does a completion carry an Approval Number while a split-tender payment must not?
5. How long may a pump controller hold a credit completion before sending it?

<details>
<summary>Show answers</summary>

1. Reversal: `000417`. Next new sale: a new number, for example `000418`.
2. Remaining: `1500` ($15.00). Reversal: `2500` (the approved amount). TOR: `4000` (the requested amount).
3. `S020` (cancellation), with the same Approval Number and Sequence Number as the authorization.
4. An Approval Number on a purchase makes it "preauthorized", so the host does not ask the issuer (E5). That is correct for a completion of an earlier authorization, and wrong for a new payment.
5. 55 minutes (§8.1.3). Debit and stored value: 15 minutes.

</details>

---

# Module 6 – Time-outs and time-out reversals

## 6.1 What is a time-out?

The terminal (or host/controller/POS system) starts a **30-second timer** when it sends a financial request. A time-out happens when (§2.3.1):
- no response arrives within 30 seconds, **or**
- a response arrives **after** 30 seconds. A late response is **ignored**.

**Why it is dangerous:** the issuer may have approved the purchase, but the terminal never heard about it. If nothing is done, the customer can be charged while the merchant thinks the sale failed. The fix is a **time-out reversal (TOR)**, Transaction Type `Z`.

## 6.2 TOR rules in plain words (§2.3, §2.3.1, §2.3.4)

| # | Rule |
|---|---|
| 1 | A TOR is created for an unsuccessful POS purchase/capture, CAT purchase/capture or mail/phone purchase. |
| 2 | Never send a TOR before the 30-second time-out has expired. |
| 3 | Send it from the **same device** as the original. |
| 4 | Queue it. Send it **ahead of the next financial transaction** from that device. If there is no new transaction before end of day, send it just **before the settlement request**. |
| 5 | Use the **same Sequence Number** as the original. |
| 6 | **Any** response (approval or decline) completes the TOR. Only another time-out or no response does not. |
| 7 | Never attempt a TOR more than **3 times**. If there is no valid response after three attempts on each available connection route, log an error in the electronic journal and clear the TOR. |
| 8 | If several TORs are queued, send **no more than one every 30 seconds**. |
| 9 | Only for **financial** transactions. To release an authorization-only hold, send a **cancellation** (`S`). |
| 10 | Not supported for a **debit completion**, nor for debit POS or CAT capture. |
| 11 | Send it on the **same business day** as the original. |
| 12 | For a completion: finish the TOR **before** resending the completion, or you risk voiding the resubmitted completion. |
| 13 | After **more than three consecutive time-outs** (IP), the line is marked "down" and a communications test is sent every 30 seconds until the host answers. |
| 14 | Offline transactions are forwarded only **after all queued TORs got a valid response**. |

BUYPASS declines a TOR as an **unmatched reversal** when it never received the original, or when the original was already reversed (§2.3.1). That decline still completes the TOR.

## 6.3 A timeline (illustrative)

| Time | Event |
|---|---|
| 10:00:00 | Purchase `0020`, sequence `000001`, $15.00 sent. Timer starts. |
| 10:00:30 | No response. **Time-out.** The terminal queues a TOR: `Z020`, sequence `000001`, amount `1500`, no Approval Number. |
| 10:00:42 | A late response arrives. It is **ignored**. |
| 10:05:00 | The next customer uses the **same** terminal. The terminal sends the TOR **first**, then the new purchase with sequence `000002`. |
| 10:05:01 | The host answers the TOR (approved or declined: either way the TOR is done), then answers the new purchase. |

```mermaid
sequenceDiagram
    participant T as Terminal
    participant B as BUYPASS host
    T->>B: Purchase 0020, sequence 000001, amount 1500
    Note over T: 30 seconds pass with no answer, so this is a time-out
    Note over T: Queue TOR Z020, sequence 000001, amount 1500
    B--xT: Late response arrives and is ignored
    Note over T: Next customer at the same device
    T->>B: TOR Z020, sequence 000001, sent first
    T->>B: New purchase 0020, sequence 000002
    B-->>T: TOR response, approved or declined, TOR complete
    B-->>T: Response to the new purchase
```

## 6.4 Reviewing a TOR file (real example)

**Files:** [TD-TC-000423.step1.purchase.json](../../test_data/TD-TC-000423.step1.purchase.json) and [TD-TC-000423.step2.timeout-reversal.json](../../test_data/TD-TC-000423.step2.timeout-reversal.json)

| Check | Rule | Step 1 | Step 2 (TOR) | Result |
|---|---|---|---|---|
| Transaction Type | `Z` = TOR | `0` | `Z` | ✅ |
| Same device | Same Terminal ID (§2.3.1) | `BGEN905847458928987770` | same | ✅ |
| Same Sequence Number | E86, §2.3.1 | `000001` | `000001` | ✅ |
| Same card | Matching uses the Account Number (§2.3.1) | `5166753026713183` | same | ✅ |
| Amount | Original requested amount (§10.1.2.1) | `1500` | `1500` | ✅ |
| Approval Number | None was received | empty | empty | ✅ |
| Segment 130 | Not required on reversals (§10.14.2.4) | present | absent, Number of Segments `02` | ✅ |
| Entry mode | Same as the original (App. J note 1) | `051` | `051` | ✅ |
| Segment Length | 64 characters + 17 separators | `081` | `081` | ✅ |
| Expiry format | Follow-on credit: YYMM (§10.1.8.2) | `0131` | `0131` (month 31 if YYMM) | ⚠️ REVIEW → `3101` |
| Local Date and Local Time | *"Merchant should also send terminal local date and time for … Time out Reversal transactions"* (E49) | empty | empty | ⚠️ REVIEW |
| Terminal ID state code | Positions 3–4 = ANSI code (E102, App. D) | `EN` | `EN` | ❌ FAIL |

Step 1 also has the same chip and Segment 111 defects as TD-TC-000422 (E188 `25`, missing Table 030).

## 6.5 Retries and "next transaction" (real examples)

- [TD-TC-000430](../../test_data/TD-TC-000430.step2.timeout-reversal.json): step 2 is the TOR and steps 3 and 4 are TOR retries. That is **3 attempts**, the maximum ✅. All three use identical data ✅ (E2 says a retry of a follow-on uses the same credentials as the first attempt). The 30-second spacing cannot be seen in the data, so the **test case** must state it.
- [TD-TC-000429](../../test_data/TD-TC-000429.step3.next-transaction.json): step 3 is the next sale from the same terminal with a **new** Sequence Number `000002` ✅. The test case must say that the TOR is sent **before** it.

## 6.6 Negative test ideas

| Idea | Expected behaviour |
|---|---|
| Send the TOR at 20 seconds | Not allowed: wait for the 30-second time-out |
| Send the TOR from a different terminal | Not allowed: same device only |
| A 4th TOR attempt | Not allowed: maximum 3 |
| Two queued TORs sent 5 seconds apart | Not allowed: at most one every 30 seconds |
| TOR for an authorization only | Not allowed: use a cancellation `S` |
| TOR for a debit completion | Not supported |
| TOR on the next business day | Not allowed: same business day |
| TOR answered with a decline | The TOR is complete; remove it from the queue |
| TOR for a transaction the host never received | Declined as unmatched; the TOR is complete |
| TOR after a partial approval | Amount = requested amount |

## 6.7 Check yourself

1. A purchase is sent at 09:00:00. What is the earliest time a TOR may be sent?
2. The TOR gets a **decline**. Must the terminal retry it?
3. No new transaction happens at the device all day. When is the TOR sent?
4. Which Sequence Number does the TOR use?
5. Why does a TOR have no Approval Number?

<details>
<summary>Show answers</summary>

1. After 09:00:30, and only when it is sent ahead of the next financial transaction from that device (or before settlement).
2. No. Any response, approval or decline, completes the TOR.
3. Immediately before the settlement request.
4. The same as the original transaction.
5. Because no response was received, so the terminal never got an Approval Number.

</details>

---

# Module 7 – Responses and decline codes

## 7.1 The response layout (§11.1.2)

The financial transaction response has **fixed positions and no Field Separators**. Read it by position.

| Position | Length | Element | Field | Notes |
|---|---|---|---|---|
| 1 | 1 | E83 | Response Code | Approved, declined, partial and so on |
| 2 | 1 | E30 | Download Indicator | `0` none, `1` partial load, `8` update key ID and key, `9` device can update its public key |
| 3–8 | 6 | E45 | Initiation Date | `MMDDYY`, set by BUYPASS |
| 9–12 | 4 | E46 | Initiation Time | `HHMM`, set by BUYPASS |
| 13–18 | 6 | E86 | Sequence Number | Echo of the request |
| 19–27 | 9 | E6 | Approved Amount | Zero-filled |
| 28–33 | 6 | E5 | Approval Number | Keep it for follow-ons |
| 34–58 | 25 | E2 | Account Number | Fixed 25 in the response |
| 59–60 | 2 | E26 | Decline Code | Why it was declined |
| 61–62 | 2 | E7 | Authorizer Code | Who decided (App. C) |
| 63–64 | 2 | E8 | Authorizer Response Code | The authorizer's own code |
| 65–68 | 4 | E119 | Settlement Date | `MMDD` |
| 69 | 1 | E115 | Additional Information Data Segment Flag | `1` = Segment 112 follows |
| 70 | 1 | E61 | Number of Print Lines | 1 to 3 |
| 71–101 | 31 | E101 | Terminal Display/Printer Message | Repeated up to 3 times |

## 7.2 Decoding an approved response (illustrative)

| Field | Value | Meaning |
|---|---|---|
| Response Code | `0` | Approved, purchase/capture |
| Download Indicator | `0` | No download needed |
| Initiation Date / Time | `110526` / `1432` | 5 November 2026, 14:32 |
| Sequence Number | `000001` | Matches our request ✅ |
| Approved Amount | `000001500` | $15.00, the full amount |
| Approval Number | `123456` | Copy into the reversal if needed |
| Account Number | the card number, 25 characters | – |
| Decline Code | blank | Not declined |
| Authorizer Code | `03` | MasterCard (App. C) |
| Authorizer Response Code | `00` | From the authorizer (illustrative value) |
| Settlement Date | `1106` | Money settles on 6 November |
| Additional Information flag | `0` | No Segment 112 |
| Number of Print Lines | `1` | One display line |
| Terminal Display/Printer Message | `APPROVED 123456` + spaces to 31 characters | Print what is sent |

## 7.3 Response Code values (E83) – the ones you need

| Code | Meaning | What the device does |
|---|---|---|
| `0` | Approved – purchase/capture | Complete the sale |
| `1` | Approved – communications test. **Declined – all other transactions** | Check the Decline Code |
| `2` | Approved – authorization only | Hold placed; a completion follows |
| `3` | Approved – authorization only with AVS | Check the AVS result in Segment 112 |
| `4` | Approved – purchase/capture with AVS | Check AVS. To refuse the sale anyway, send a purchase reversal (§10.1.3). |
| `5` | Approved – totals | Totals received |
| `F` | Approved – **partial** approval | Ask for the remaining balance (§10.1.2.1) |
| `S` | Declined – retry the transaction | Retry |
| `L`, `M`, `X` | EMV key load results (also used for other functions) | See E83 for the full list |

**Beginner trap:** `1` means **declined** for every financial transaction. It means "approved" only for a communications test.

## 7.4 Decline Codes the device can act on (App. H)

| Decline Code | Authorizer | Display | What to do |
|---|---|---|---|
| `2D` | HOST | INVALID PIN | Ask for the PIN again |
| `FZ` | DSCV (Discover) | INVALID PIN | Ask for the PIN again |
| `KS` | BASE | INVALID PIN | Ask for the PIN again |
| `3A` | FLT | REENTR EMPL # | Re-enter the employee number (fleet) |
| `3F` | FLT | REENTR PIN NO | Re-enter the PIN (fleet) |
| `I1`, `I2`, `I3` | INAS | INVLD ID / DRIVER / VEHICLE | Re-enter the ID, driver or vehicle number |
| `W2`, `W3` | GECC | INV DRIVER / VEHICLE | Re-enter the driver or vehicle ID |
| `4I` | AR | PLEASE RETRY | Timed out: resubmit |
| `6C` | DIAL | TRY AGAIN | Timed out: resubmit |
| `K=` | Visa | NOT APPROVED | Stop recurring payments |
| `K#` | Visa | NOT APPROVED | Do not resubmit the same transaction |
| `4M` | AR | PLEASE RETRY | Declined TransArmor transaction (token not retrieved) |

For other Decline Codes, the device shows the decline message and ends the transaction (E26).

## 7.5 Two more illustrative responses

**Partial approval:** Response Code `F`, Approved Amount `000001000` ($10.00 of the $15.00 asked), Approval Number `654321`. If the issuer returned a card balance, the Additional Information flag is `1` and the balance is in Segment 112.

**Debit PIN error:** Response Code `1` (declined), Decline Code `2D`, display "INVALID PIN". The terminal asks the customer to enter the PIN again. It does not ask for the other data again (App. H: the device stores what was already entered).

## 7.6 Who decided? Authorizer Codes (App. C)

| Code | Authorizer | Code | Authorizer |
|---|---|---|---|
| `01` | American Express | `07` | STAR Network Southeast |
| `02` | Visa | `14` | BUYPASS (internal) |
| `03` | MasterCard | `28` | NYCE |
| `04` | Discover Network | `40` | Maestro Direct |
| `06` | PULSE | `48` | Interlink |

## 7.7 ISO 8583 comparison [INDUSTRY]

| ATL105 response field | Similar ISO 8583 field |
|---|---|
| Response Code (E83), Decline Code (E26) | DE39 Response code (`00` approved, `05` do not honour, `51` insufficient funds, `55` incorrect PIN …) |
| Approval Number (E5) | DE38 Authorization ID response |
| Approved Amount (E6) | DE4 / DE6 amounts |
| Sequence Number (E86) | DE11 STAN (similar role) |
| Settlement Date (E119) | DE15 Settlement date |

This mapping is a learning aid, not an official BUYPASS mapping.

## 7.8 Check yourself

1. A response starts with `F01105261432000001000001000654321`. Read the Response Code, date, time, Sequence Number, Approved Amount and Approval Number.
2. A purchase response has Response Code `1`. Approved or declined?
3. The Download Indicator is `9`. What does it mean?
4. Which field tells you that Segment 112 follows?

<details>
<summary>Show answers</summary>

1. Position 1 `F` = partial approval. Position 2 `0` = no download. Positions 3–8 `110526` = 5 November 2026. Positions 9–12 `1432` = 14:32. Positions 13–18 `000001`. Positions 19–27 `000001000` = $10.00. Positions 28–33 `654321`.
2. Declined.
3. The device can update its public keys (CA Public Key File): the checksum it sent does not match the host's (E30).
4. The Additional Information Data Segment Flag (E115), position 69: `1` = Segment 112 follows.

</details>

---

# Module 8 – Totals and settlement

## 8.1 Two kinds of totals (§9.3)

BUYPASS keeps two sets of daily totals for each merchant:

| Totals | What they are | Read only | Read and reset / cut |
|---|---|---|---|
| **Shift totals** | "Scratch" totals from shift to shift. They **do not affect settlement**. | `111111` | `999999` – read, end the shift, reset to zero |
| **Settlement totals** | Totals for a 24-hour business day. Used for settlement. | `MMDDYY` (a settlement date), `333333`, `444444`, `555555` | `222222` – read and **cut** (close the day early). **Variable-cut merchants only.** |

**Totals Date codes (E105):**

| Code | Meaning |
|---|---|
| `MMDDYY` | Totals for that settlement date (read only) |
| `111111` | Shift totals since the last `999999` (read only) |
| `999999` | Shift totals since the last `999999`, then clear them |
| `222222` | Totals for the current settlement date; end the date and roll to the next one |
| `333333` | Totals for the most recent date with activity |
| `444444` | Totals for the second most recent date with activity |
| `555555` | Totals for the third most recent date with activity |

Totals cannot be requested for a date earlier than the third most recent date with activity (E105).

## 8.2 Settlement timing (illustrative, using §9.3.2)

- The merchant's end of business day (cut time) is 6:00 p.m.
- BUYPASS runs settlement at **2:00 p.m.**
- So sales made on 5 November before 6:00 p.m. settle at 2:00 p.m. on **6 November**. Their responses carry Settlement Date `1106`.
- To read the totals of business day 5 November by date, request settlement date `110626`. The spec says: *"to retrieve totals for a current business day, request totals using a settlement date equivalent to the business day plus one day."*

**Before settlement:** send all queued TORs (§2.3.1), and on fuel pumps send all queued completions and the Daily Exception Log (§8.1.3). The pump controller should connect 15 minutes before the cut time if totals were not processed.

## 8.3 The totals request (§11.4.1.1, §12.6)

- Data Section 1: `ATL105` + Number of Segments, which is always `01`.
- **No Segment 100.** The only segment is Segment 105.
- Prompt Code is the 3-character special code `990`.

**Real file:** [TD-TC-000431.step2.totals.json](../../test_data/TD-TC-000431.step2.totals.json) (step 1 was a $15.00 purchase on the same terminal)

| # | Field | Value | Characters | Check |
|---|---|---|---|---|
| 1 | Segment Type | `105` | 3 | ✅ |
| 2 | Segment Length | `111` | 3 | ⚠️ see the count below |
| 3 | Information Byte | `0` | 1 | ✅ |
| 4 | Terminal Identifier | `THBJ655319750891829858` | 22 | ❌ positions 3–4 `BJ` are not an ANSI code |
| 5 | Prompt Code | `990` | 3 | ✅ fixed value |
| 6 | Employee Number | empty | 0 | ✅ conditional |
| 7 | Password | empty | 0 | ⚠️ the device prompts for a password that must match the merchant profile (§9.3). Confirm whether the test merchant needs one. |
| 8 | Totals Date | `222222` | 6 | ⚠️ read and cut: variable-cut merchants only (§9.3.2.2) |
| 9–11 | Hardware, Software, Firmware Version | `EE8PYSLD`, `52V803HZ`, `ZL3YI4RM` | 8 + 8 + 8 | ⚠️ random values; must be those of the certified device |
| 12 | Sequence Number | `000001` | 6 | ⚠️ the step 1 purchase on the same terminal also used `000001`; each transaction should have its own number (E86) |
| 13 | Currency Code | `840` | 3 | ✅ US dollar |
| 14 | Grand Total | `00000000` | 8 | ❌ $0.00, although one $15.00 sale was made |
| 15 | Card Label | `CC` | 2 (should be 4) | ⚠️ E13: fixed 4, left-aligned, space-filled → `CC··` |
| 16 | Card Type Total Count | `00001` | 5 | ✅ one transaction |
| 17 | Card Type Total Amount | `00000000` | 8 | ❌ expected `00001500` if the sale was approved |

**Length count:** fields 1–14 = 79 characters + 14 separators = 93. Card totals with the label padded to 4: 4 + 5 + 8 = 17. Total **110**. The file declares `111`. That would need one more separator after the card totals, which §12.6 does not describe. → **REVIEW** with the SME (likely FAIL).

**Card Labels (E13):** `CC` MasterCard/Visa, `TE` Amex, `DS` Discover/Diners/JCB, `AO` authorization only, `DB` debit, `FL` fleet, `CS` cash, `PR` proprietary, `CK` check, `EF` EBT food stamp, `EC` EBT cash, `SV1`–`SV4` stored value, `ECA`, `EWIC`, `EK`. Up to 18 card totals, in that order, only when there is data.

## 8.4 Check yourself

1. Which Totals Date reads shift totals **without** resetting them?
2. Which one closes the business day early, and who may use it?
3. Business day = 10 March 2026, merchant cut time 6:00 p.m. Which settlement date do its sales get?
4. What must be sent before the settlement request?
5. A totals request shows Card Type Total Count `00002` and Card Type Total Amount `00000000`. What do you check?

<details>
<summary>Show answers</summary>

1. `111111`.
2. `222222`, variable-cut merchants only.
3. 11 March (Settlement Date `0311`), because BUYPASS settles at 2:00 p.m. the next day.
4. All queued TORs (and for fuel controllers, queued completions and the Daily Exception Log).
5. Whether two transactions really totalled $0.00. If the test made approved sales, the amount and the Grand Total are wrong.

</details>

---

# Module 9 – Product codes and fleet data

## 9.1 Two product code lists – do not mix them up

| List | Used where in ATL105 | Source |
|---|---|---|
| **ATL105 Appendix F, "Valid Payment Systems Product Codes"** | Element 77 Product Code in **Segment 102** (request): what was sold | [ATL105] App. F |
| **Conexxus Payment System Product Codes (PSPC)** | **Segment 112, Additional Information Table 034**, Host-based Purchase Restriction (**response**), for Visa Fleet EMV 2.0 and MasterCard Enhanced Fleet EMV | [ATL105] App. K-27, [PSPC] |

Many numbers are the same in both lists (`001` unleaded, `102` car wash, `400` general merchandise, `955` cash back). But they are **not identical**. Example: code `035` is "Other fuel (nontaxable)" in App. F, while Conexxus PSPC v3.7 lists `035` as a deprecated biodiesel code. **Always check Segment 102 codes against App. F.**

## 9.2 App. F code ranges and examples

| Range | Group | Examples |
|---|---|---|
| `000` | Not used | – |
| `001`–`099` | Motor fuel | `001` Unleaded (88 octane or less), `002` Unleaded Plus (89–91), `003` Super Unleaded (92+), `019` Diesel, `020` Diesel—Premium, `026` E-85 |
| `100`–`149` | Automotive products and services | `102` Car wash, `103` Oil change, `104` Oil filter |
| `150`–`174` | Aviation fuel | – |
| `175`–`224` | Aviation products and services | – |
| `225`–`249` | Marine fuel | – |
| `250`–`299` | Marine products and services | – |
| `300`–`399` | Other fuel | – |
| `400`–`599` | Merchandise | `400` General merchandise, `401` General ice, `411` Cigarettes, `412` Tobacco—Other |
| `600`–`899` | Reserved, debit surcharge, proprietary and FSA/HRA codes | See App. F |
| `900`–`949` | Negative codes | `900`–`904` Discount 1–5, `905`–`909` Coupon 1–5, `913` Split tender |
| `950`–`999` | Administrative | `950`–`954` Tax 1–5, `955` Cash back, `956` Cash back fee |

## 9.3 Segment 102 rules (§12.3)

| Rule | Example |
|---|---|
| Fuel products are always **first** | Diesel line before the car wash line |
| A **unique** Product Code for each type of fuel | Unleaded and diesel each get their own line |
| At most **10** products | – |
| Product amounts must add up to Fuel + Nonfuel + Tax + Cash in Segment 100 | `4250` + `800` = `5050` = E41 `4250` + E58 `800` |
| If tax product codes are included, their total is also in E99 | – |
| All fuel merchants must send fuel and nonfuel product data | – |
| Not for Comdata cards; never together with Segment 157 (the transaction is declined) | – |

**Quantity (E81) and Unit Price (E107):** the **first digit** says how many decimal places follow (maximum 3).

| Value | Means | Why |
|---|---|---|
| `34170` | 4.170 | `3` decimals, then `4170` |
| `010` | 10 | `0` decimals, then `10` |
| `205` | 0.05 | `2` decimals, then `05`. `25` would be invalid. |
| `31199` | $1.199 per unit | `3` decimals, then `1199` |
| `3059` | $0.059 per unit | `3` decimals, then `059`. `359` would be invalid. |

**Units of Measure (E106):** `G` gallon, `L` liter, `I` imperial gallon, `U` unit, `C` case/carton, `K` kilogram, `P` pound, `Q` quart, `Z` ounce, `H` hours, `M` EV charging minutes, `W` EV kilowatt-hours, `O` other.

**Service Level (E87):** `S` self-serve, `F` full serve, `N` mini-serve, `X` maxi-serve, `H` high-speed dispense, `O` other / fuel not present.

## 9.4 Worked example – decode App. B's products

```
S 02 | 001 G 34170 \ 31199 \ 500 \ | 411 U 010 \ 2179 \ 1790 ▲
```

| Part | Value | Meaning | Math check |
|---|---|---|---|
| Service Level | `S` | Self-serve | – |
| Number of Products | `02` | Two lines | – |
| Product 1 | `001` `G` | Unleaded fuel, gallons | – |
| Quantity / Unit Price / Amount | `34170` / `31199` / `500` | 4.170 gal × $1.199 = $5.00 | 4.170 × 1.199 = 4.99983 ≈ 5.00 ✅ |
| Product 2 | `411` `U` | Cigarettes, units | – |
| Quantity / Unit Price / Amount | `010` / `2179` / `1790` | 10 packs × $1.79 = $17.90 | ✅ |

Fuel is first ✅. Segment 100 carries Fuel `500` and Nonfuel `1790` ✅.

## 9.5 Fleet data – Segment 101 (§12.2)

Fleet cards are used for company vehicles. The issuer often wants extra prompts (odometer, vehicle, driver), and it may restrict purchases to fuel.

| Field | Element | Max length | Meaning |
|---|---|---|---|
| Odometer | E64 | 8 | Vehicle odometer reading |
| Vehicle Number | E108 | 10 | Vehicle number |
| Job Number | E47 | 10 | Job number |
| Driver/Identification Number | E31 | 10 | Driver number (unencrypted) |
| Fleet Employee Number | E40 | 10 | Employee number |
| License #, Job ID, Department #, Customer Data, User ID, Vehicle ID# | E158–E163 | 8 to 12 | Other prompts |
| Fleet Tag 1 to 5 | – | 34 | Sent **only in an authorization completion** (for example `DLS`, `PON`, `INV`, `VIN`, `HUB`) |

Rules:
- Segment 101 is included in all fleet card requests, but **never together with** the Enhanced Fleet segment 145 (§12.2).
- Which prompts an issuer needs is in the *BUYPASS Petroleum Industry Processing Specifications*, not in ATL105.
- Fleet decline codes that ask for re-entry: `3A`, `3F`, `I1`, `I2`, `I3`, `W2`, `W3` (Module 7).

**Real example – a spec ambiguity (TC-002173, review item R-07):** only Odometer `0128345` and Vehicle `0042` are filled. Is the length `021` (no empty trailing fields), `030` (no fleet tags outside a completion) or `035` (a separator for every empty field)? Different parts of the spec point to different answers, and there is no fleet example in the spec. → **REVIEW**, not a defect. See the [walkthrough](../TC-002172-2176/TC-002173_Step-by-Step_Check_Walkthrough.md), Step 5.

## 9.6 Check yourself

1. A fleet card buys diesel for $60.00 and a car wash for $8.00. Which codes, in which order? Which Segment 100 amount fields?
2. Write a quantity of 0.25 with 2 decimals.
3. A Segment 102 product code is checked against Conexxus PSPC and marked "deprecated". Is that the right list?
4. Can Segment 101 and Segment 145 be sent together?

<details>
<summary>Show answers</summary>

1. `019` Diesel first, then `102` Car wash. Fuel Purchase Amount `6000`, Nonfuel Amount `800`. The product amounts add up to `6800`.
2. `225` (`2` decimals, then `25`).
3. No. Segment 102 uses ATL105 App. F. Conexxus PSPC is used for the Host-based Purchase Restriction in Segment 112, Table 034.
4. No (§12.2).

</details>

---

# Module 10 – EMV chip data

## 10.1 Why chip cards are safer [INDUSTRY]

A magnetic stripe always holds the same data, so it can be copied. A chip creates a **new cryptogram for every transaction**, using a secret key inside the card and transaction details such as the amount and a random number. The issuer checks the cryptogram. A copied cryptogram does not work for a new transaction.

## 10.2 How chip data is stored – TLV

Chip data (E190) is binary. The repo shows it as hex text (2 hex characters = 1 byte). Its structure:

```
0145 | 5F2A 02 0840 | 5F34 01 01 | 82 02 5800 | ...
│      │    │  │
│      │    │  └ Value: 2 bytes
│      │    └ Length: 02 bytes
│      └ Tag: 5F2A (Transaction Currency Code)
└ 2-byte BCD length of the tag data that follows: 145 bytes (App. R)
```

- **E189 EMV Chip Data Length** = all bytes in E190 = 2 (BCD length) + 145 (tags) = **147** ✅.
- **Tag size rule (E190):** if the last five bits of the first byte are all 1, the tag is 2 bytes long. `9F` = 1001 **1111** → 2-byte tag (`9F02`). `9C` = 1001 **1100** → 1-byte tag.
- **Must contain:** the exact values that were present on the card–terminal interface; the AID (`9F06`) or DF Name (`84`).
- **Must not contain:** tag `5A` (PAN) or tag `57` (Track 2 equivalent data). (E190)

**Worked TLV:** `9F02 06 000000001500` → tag `9F02` (Amount, Authorized), length `06` (6 bytes = 12 hex digits), value `000000001500` = $15.00.

## 10.3 Full decode of a real chip data field

**Real file:** [TD-TC-000422.step1.purchase.json](../../test_data/TD-TC-000422.step1.purchase.json). Tag names are from EMV [INDUSTRY].

| # | Tag | Name | Value | Plain meaning | Check |
|---|---|---|---|---|---|
| – | prefix | Chip data length (BCD) | `0145` | 145 bytes of tags follow | 2 + 145 = 147 = E189 ✅ |
| 1 | `5F2A` | Transaction Currency Code | `0840` | US dollar | ✅ |
| 2 | `5F34` | PAN Sequence Number | `01` | Card sequence 1 | ❌ E188 must be `001`; the file has `25` |
| 3 | `82` | Application Interchange Profile | `5800` | What the card supports | Info |
| 4 | `84` | Dedicated File Name | `A0000000042203` | Mastercard US common debit AID | ⚠️ with card type `020` credit (see 10.4) |
| 5 | `95` | Terminal Verification Results | `8000048000` | Offline data authentication not performed; online PIN entered; over floor limit | ⚠️ see `9F34` |
| 6 | `9A` | Transaction Date | `180301` | 1 March 2018 (YYMMDD) | ⚠️ old sample date |
| 7 | `9C` | Transaction Type | `00` | Purchase of goods or services | ✅ for a purchase |
| 8 | `9F02` | Amount, Authorized | `000000001500` | $15.00 | ✅ equals Nonfuel Amount `1500` |
| 9 | `9F03` | Amount, Other | `000000000000` | No cash back | ✅ Cash Amount is empty |
| 10 | `9F06` | Application Identifier | `A0000000042203` | Same AID | ✅ (E190 needs `9F06` or `84`) |
| 11 | `9F10` | Issuer Application Data | `010103A40000DAC0` | Issuer's private data | Info |
| 12 | `9F1A` | Terminal Country Code | `0840` | United States | ⚠️ the Terminal ID has no valid state code |
| 13 | `9F1E` | Interface Device Serial Number | `3132333435363738` | ASCII "12345678" | Info (sample value) |
| 14 | `9F26` | Application Cryptogram | `B4302C8AE8B7E91C` | The one-time code (ARQC) | ❌ the same value appears in other files |
| 15 | `9F27` | Cryptogram Information Data | `80` | ARQC: "please go online to the issuer" | ✅ |
| 16 | `9F33` | Terminal Capabilities | `E0F0C8` | Keyed, magstripe and **contact chip**; PIN and signature supported | ⚠️ Table 031 says `00` |
| 17 | `9F34` | CVM Results | `5E0302` | **Signature**, successful | ⚠️ `95` says online PIN entered |
| 18 | `9F35` | Terminal Type | `22` | Attended, merchant-operated, online-capable | ✅ attended counter |
| 19 | `9F36` | Application Transaction Counter | `01D0` | Card counter 464 | ❌ the same value appears in other files |
| 20 | `9F37` | Unpredictable Number | `8042484C` | Random number from the terminal | ❌ the same value appears in other files |
| 21 | `9F41` | Transaction Sequence Counter | `012850` | Terminal counter | Info |
| 22 | `9F53` | Transaction Category Code | `52` | "R" = retail (Mastercard) | Info |

No `5A` and no `57` ✅.

## 10.4 Cross-checks you should always do

| Cross-check | Rule | Result in TD-TC-000422 |
|---|---|---|
| `9F02` = message amount | Chip amount and message amount must agree [INDUSTRY] | ✅ |
| `9F03` = Cash Amount (E17) | Cash back appears in both places | ✅ |
| `9C` matches the transaction | `00` purchase, `09` purchase with cash back, `20` refund [INDUSTRY] | ✅ here. ⚠️ [TD-TC-000433.step2.return.json](../../test_data/TD-TC-000433.step2.return.json) is a return but has `9C` = `00` |
| `5F34` matches E188 | `5F34` `01` → E188 `001` (E188) | ❌ |
| Country `9F1A` matches the Terminal ID state | US code `0840` needs a US ANSI state code (App. D) | ❌ |
| `9F33` matches Table 031 | Contact chip reader → `05` or `12` (App. I-20) | ⚠️ REVIEW |
| CVM agrees with the PIN block | `9F34` signature, `95` online PIN entered, PIN block empty | ⚠️ REVIEW: the sample is not internally consistent |
| AID matches the card type | US common debit AID with credit `020`. Signature debit is sent with a credit Prompt Code (E78), so this may be fine. | ⚠️ REVIEW |
| Cryptogram, ATC and random number are unique | `9F26`, `9F36`, `9F37` change every transaction [INDUSTRY] | ❌ the same chip data string appears in TD-TC-000417, TD-TC-000421 step 2, TD-TC-000422 step 1 and TD-TC-000433 step 2, for **different cards** |
| Table 030 present | Required for all EMV transactions (App. I-19) | ❌ missing |

The reuse finding matches defect D-07 in the [Interlink defect log](../../Interlink%20Debit/Manual%20Validation%20Report/Consolidated_Defect_Log.md) ("random values reused").

**Cash back example (Interlink D-06):** a $15.00 purchase with $5.00 cash back should have `9C` = `09`, `9F03` = `000000000500` (equal to E17), and `9F02` = `000000002000` (purchase + cash).

## 10.5 EMV Additional Information (E118, App. T)

When the EMV Additional Information Indicator is `001` (EMV Table Data), the only valid request values are:

| Value | Meaning |
|---|---|
| `EMVYES` | The device can receive EMV table data |
| `EMVNOT` | The device cannot receive EMV table data |

**Real defect:** TC-002173 sent 984 random characters here (FL-04). The fix is `EMVYES` or `EMVNOT` with length `006`.

## 10.6 Chip keys and downloads

- The **CA Public Key File Checksum** (E187) tells the host which chip key file the device is using.
- If it does not match the host, the response Download Indicator is `9` (the device can update its public keys, E30).
- EMV key load responses use Response Codes `L` (last block), `M` (more pending) and `X` (not required, or checksum already matches) (E83).

## 10.7 Check yourself

1. How many bytes is `9F26 08 B4302C8AE8B7E91C`, including tag and length?
2. A reversal has no Segment 130. Defect?
3. A cash-back chip purchase has `9C` = `00`. What do you report?
4. Two different cards have the same `9F26`. Why is that a problem?
5. Which two tags must never appear in E190?

<details>
<summary>Show answers</summary>

1. 2 (tag) + 1 (length) + 8 (value) = 11 bytes.
2. No. EMV data is not required on reversals (§10.14.2.4).
3. `9C` should be `09` (purchase with cash back) [INDUSTRY], and `9F03` and `9F02` must match the cash and total amounts. Report it as a FAIL against E190 ("exact values … card to terminal interface"), as in Interlink D-06.
4. A cryptogram is unique to one card and one transaction. Reused values mean the data was copied, so the test does not prove anything about chip processing.
5. `5A` (PAN) and `57` (Track 2 equivalent data).

</details>

---

# Module 11 – Stand-in, offline and store-and-forward

## 11.1 What is stand-in?

**Stand-in** means someone other than the usual decision-maker answers, because the decision-maker cannot be reached.

**Story (illustrative):** at 2:00 a.m. the issuer's system is down for maintenance. A driver taps a card at a pump. The network can still answer for the issuer, using limits the issuer set earlier. That is network **stand-in processing (STIP)** [INDUSTRY].

## 11.2 Who can stand in

| Level | Who decides | What ATL105 says | Source |
|---|---|---|---|
| Network STIP | The network, on the issuer's behalf | STIP shows up indirectly. Example: Visa CVV2 result `P` can mean STIP answered after an issuer-unavailable response (App. K-10). | [ATL105], [INDUSTRY] |
| Terminal floor limits | The terminal, within limits downloaded from BUYPASS | Table load segment DL8 "EMV Terminal Floor Limits": RID, **Stand-in Indicator** (`1` no stand-in, `2` domestic only, `3` domestic and foreign), **Floor Limit** (maximum allowable stand-in value), BUYPASS card type | [ATL105] §12.49, E233–E236 |
| Controller offline approval | The merchant's controller while the line is down | Fuel controllers: offline limits are configurable (amount, number of transactions, total offline amount); offline approval numbers start at `LA0001` | [ATL105] §8.1.2 |
| EBT | **Nobody** | No stand-in mode for EBT. If a retailer chooses store-and-forward for EBT anyway, the retailer takes all the risk. | [ATL105] §10.5.1.4 |

## 11.3 Rules for forwarding offline transactions

| Rule | Source |
|---|---|
| Offline transactions are forwarded only after **all queued TORs** got a valid response | §2.3.1 |
| All offline transactions must send **full unaltered track data** | §10.1.8.2 note |
| A fuel controller resubmits a failed transaction up to three more times (or reformats and resubmits once). After that, it goes to the **Daily Exception Log**, which is retried once before settlement. | §8.1.2 |
| Stored completions: debit and stored value within 15 minutes; credit within 55 minutes | §8.1.3 |
| Store-and-forward EBT: the PIN must be stored encrypted, and the balance must not print on the receipt | §10.5.1.4 |

## 11.4 Risk and test ideas

**Risk:** a stand-in or offline approval is made without the issuer's live checks (balance, blocked card, fraud). Someone carries the loss if the card is bad: the issuer for STIP within its limits, the merchant for store-and-forward [INDUSTRY].

**Test ideas:**
- Line down, then up: queued TORs are sent **before** offline transactions.
- Offline approval numbers increase from `LA0001`.
- A transaction above the floor limit is not approved offline.
- An EBT transaction while the line is down is not approved offline.
- Offline transactions carry full track data when forwarded.

---

# Module 12 – Fraud and risk signals in test data

We do not run fraud engines, but the test data must contain realistic fraud-relevant values. Otherwise the test does not prove anything.

| Signal | Good example | Suspicious or defect | Source |
|---|---|---|---|
| Check digit | PAN passes Luhn | PAN fails Luhn | [INDUSTRY] |
| Brand and card type | Mastercard PAN with credit `020` | Visa PAN with a Mastercard AID | [INDUSTRY] |
| Expiry | Real month, right format (`0630` keyed) | Month 13; MMYY on a follow-on | E12, §10.1.8.2 |
| Entry mode and capability | `051` with `12` | `018` with `12` | App. I, App. J |
| Fallback | `801` on a chip terminal after a chip failure | Debit fallback with `79` (manual is not allowed for debit) | App. J, §10.2.1.4 |
| Chip cryptogram | New `9F26`, `9F36`, `9F37` each time | Same values across files | [INDUSTRY] |
| Chip amounts | `9F02` = message amount | `9F02` differs from the amount | E190, [INDUSTRY] |
| Country | `0840` with a US state code | `0840` with Yukon `72` | App. D |
| PIN | DUKPT PIN block on a PIN debit purchase | Empty PIN block on Interlink; PIN block on a debit reversal | §10.2.1.3, §10.2.5.1 |
| CVV2 / CVC2 | Table 004 in the request; result in the response (Mastercard: `M` match, `N` no match, `P` not processed, `U` issuer not registered) | – | App. I, App. K |
| AVS | Address or ZIP in the request; Response Codes `3` or `4` | – | §10.1.3, E83 |
| Offline / forced approval key | Disabled by default and password-protected | Enabled by default | §3.2 |

**Story (illustrative): skimming.** A thief copies the magnetic stripe of a chip card and swipes the copy. The service code still says `2xx` (chip card). A chip terminal should ask for the chip first. Test data showing a plain swipe `901` on a hybrid terminal `12` for a card with service code `201`, without any fallback entry mode, is a risk signal the issuer would act on [INDUSTRY].

**ATL105 advice on offline keys (§3.2):** *"Due to higher instances of fraud, it is highly recommended that the off-line/forced authorization key on the software/terminals be coded with a flag that will disable the key. The flag should be defaulted to off."*

---

# Module 13 – Debit rules

PIN debit is stricter than credit. These rules come up often in Interlink testing.

| Rule | Detail | Source |
|---|---|---|
| PIN required | All debit transactions need a PIN, entered on a DES-compliant device and encrypted with DUKPT, **except the purchase reversal** | §10.2.1.3 |
| No PIN on follow-ons | PIN block data is not included in completions or reversals | §10.2.5.1 |
| No manual entry | If the stripe cannot be read, ask for another swipe, up to three times, then end the transaction | §10.2.1.4 |
| Expiry | The device does not validate the expiry date for debit | §10.2.1.1 |
| Completion only once | A debit completion can be processed only once and **cannot be reversed**. If there is no response, resend it on the next dial attempt or 30 minutes later, whichever is first. | §10.2.1.2 |
| "Already captured" | Response Code `1` with Decline Code `24` on a debit completion means it was already captured: treat it as approved | §10.2.1.2 |
| No TOR | Not for a debit completion, nor for debit POS or CAT capture | §2.3, §2.3.4, §10.2.2 |
| Partial approval | POS purchase, POS purchase with cash back, POS authorization only, CAT authorization only | §10.2.2.1 |
| Signature debit | Sent with the **credit** Prompt Code | E78 |
| Track 2 | The default track for debit is Track 2 | §10.2.5.2 |
| Storage | The device must not store full magnetic stripe data | §10.2.5.1 |

**Real defects from Interlink testing [REPO]** ([defect log](../../Interlink%20Debit/Manual%20Validation%20Report/Consolidated_Defect_Log.md)):

| ID | Defect | Rule broken |
|---|---|---|
| D-01 | PIN block empty on debit purchases | PIN required (§10.2.1.3) |
| D-09 | Debit fallback uses `79` (fallback to manual) | Manual entry not allowed for debit (§10.2.1.4); use `80` |
| D-10 | Credential on file (`10`) on **original** Interlink transactions | App. J note 2: `10` is for credit brands; for debit only on follow-ons of a credit COF original |

### Check yourself

1. Does a debit purchase reversal need a PIN?
2. A debit completion gets no response. What does the device do?
3. An Interlink test keys the card number after a chip failure. Verdict?

<details>
<summary>Show answers</summary>

1. No (§10.2.1.3). The PIN block must not be included on follow-ons (§10.2.5.1).
2. Resend it on the next dial attempt or 30 minutes later, whichever comes first. Never reverse it.
3. FAIL. Manual entry is not allowed for debit (§10.2.1.4). Debit fallback is a swipe (`80`).

</details>

---

# Module 14 – Reviewing a test case end to end

## 14.1 The artifact chain [REPO]

| Artifact | Question to ask | Illustrative example |
|---|---|---|
| **BR** Business requirement | Is it really in the spec? Is the citation right? | "A MasterCard credit EMV contact purchase can be approved." (App. G `0`, App. E `020`, §12.20, E83 `0`) |
| **TS** Test scenario | Does it cover the requirement, including negative cases? | "Approved EMV contact purchase, then a purchase reversal" |
| **TC** Test case | Do the steps and expected results prove the scenario? | Step 1 expects Response Code `0`; step 2 expects the reversal to be approved |
| **TD** Test data | Would the message be accepted, and does it match the TC? | `TD-TC-xxxxxx.step1.purchase.json`, `…step2.reversal.json` |
| Traceability | Can every TD be traced to its TC, TS and BR? | `traceability_matrix_full.json` |

AI test case IDs are local to a run. Always identify a test case by **run and ID** [REPO].

## 14.2 Full worked review – a split tender

**Real files:** [TD-TC-000421.step1.purchase.json](../../test_data/TD-TC-000421.step1.purchase.json) and [TD-TC-000421.step2.split-tender.json](../../test_data/TD-TC-000421.step2.split-tender.json). This is a TD-level review: the test case file itself is not in `test_data/`.

**Step 0–1. Understand the purpose.** Step 1: $15.00 Mastercard EMV chip purchase with partial approval supported. Step 2: the split-tender payment for the remaining balance.

**Step 2. Files.** Two files, one per step ✅.

**Step 3–8. Field, code, length, chip, linking and citation checks.** Findings:

| ID | Where | Generated | Expected | Rule | Fix | Verdict |
|---|---|---|---|---|---|---|
| ST-01 | Step 2, Segment 100, `ApprovalNumber` | `<ApprovalNumber from step 1 response>` | Empty | E5 (p.368): an Approval Number in a purchase request makes it preauthorized, so BUYPASS does not ask the issuer | Remove it. The second payment needs its own authorization. | **FAIL** |
| ST-02 | Step 2, Segment 100, `NonfuelAmount` | `<NonfuelAmount from step 1 response>` | Remaining balance = step 1 requested `1500` − step 1 Approved Amount (E6, drop leading zeros) | §10.1.2.1 (p.84), E6 (p.368) | Fix the placeholder rule. The response has no "Nonfuel Amount". | **BLOCKED** (and wrong source) |
| ST-03 | Step 2, Segment 100, `SegmentLength` | `091` | `078`–`081` | E84 (p.406), §12.1 (p.223) | Recount after ST-01 and ST-02 (Module 4.10) | **FAIL** |
| ST-04 | Step 2, Segment 130, `EMVChipData` | Identical to step 1 (same `9F26`, `9F36`, `9F37`; `9F02` = `000000001500`) | New chip data: new cryptogram, counter and random number; `9F02` = the remaining amount | E190 (p.478): exact values from the card–terminal interface; [INDUSTRY] | Generate chip data for the new payment | **FAIL** |
| ST-05 | Step 2, Segment 100, `AccountNumber` | Same card as step 1 | Usually another card or tender | §10.1.2.1: "prompt for payment of the remaining balance" | Confirm the test intent with the SME | **REVIEW** |
| ST-06 | Both steps, Segment 130, `EMVCardSequenceNumber` | `25` | `001` (chip tag `5F34` = `01`) | E188 (p.477) | Pad to 3; Segment 130 length → `0191` | **FAIL** |
| ST-07 | Both steps, Segment 111 | Tables 005 and 031 only | Add Table 030 | App. I-19 (p.568) | Add the 10-digit POS Condition Code (App. Q); Segment 111 length → `042` | **FAIL** |
| ST-08 | Both steps, `TerminalIdentifier` | `VPSI780610274023830459` | Positions 3–4 = ANSI state code | E102 (p.417), App. D | Use a BUYPASS-assigned Terminal ID | **FAIL** |
| ST-09 | Both steps, Segment 111, Table 031 | `00` | `05` or `12` (chip data `9F33` shows a contact chip reader) | App. I-20 (p.569) | Confirm the terminal profile | **REVIEW** |
| ✓ | Step 2, `SequenceNumber` | `000002` | A new number | §2.3.1, E86 | – | **PASS** |
| ✓ | Step 2, Prompt Code | `0020` | A purchase | App. G | – | **PASS** |

**Step 9. Verdict:** **FAIL** (six defects), one BLOCKED item, two REVIEW items.

## 14.3 Choosing the verdict

```mermaid
flowchart TD
    A[One finding] --> B{Is the value a placeholder or a sentence}
    B -- Yes --> C[BLOCKED]
    C --> D{Was another value, such as a length, built from the placeholder}
    D -- Yes --> F[Also FAIL for that value]
    B -- No --> E{Does it break a spec rule}
    E -- Yes --> F2[FAIL]
    E -- No --> G{Allowed but doubtful, spec unclear, or needs client data}
    G -- Yes --> H[REVIEW]
    G -- No --> I[PASS]
```

| Verdict | Use it when | Example |
|---|---|---|
| **FAIL** | A spec rule is broken | E188 `25` instead of `001` |
| **BLOCKED** | Placeholder text instead of a value; cannot be sent | `<ApprovalNumber from step 1 response>` |
| **REVIEW** | Acceptable or unclear; needs SME or client confirmation | Segment 101 length `021`/`030`/`035` |
| **PASS** | Checked and correct | Sequence Number `000002` on a split tender |

## 14.4 Writing a good defect

**Weak:** "Segment length wrong in the split tender file."

**Good** (Where / Generated / Expected / Rule / Fix):

> - **Where:** `TD-TC-000421.step2.split-tender.json`, Segment 100 → `SegmentLength`
> - **Generated:** `091`
> - **Expected:** `078`–`081` (77 + the number of digits in the remaining amount), with the Approval Number empty
> - **Rule:** E84 (p.406) and §12.1 (p.223): the length counts all characters plus all Field Separators. E5 (p.368): no Approval Number on a new purchase.
> - **Fix:** remove the Approval Number, fill in the remaining amount, recount the length.

Tips:
- Quote the exact sentence from the spec.
- Cite section, element or appendix **and** the 2026-4 PDF page.
- One defect = one problem. Link related defects (for example, ST-03 depends on ST-01 and ST-02).
- Never paste real card data. Masked or synthetic only.

## 14.5 What the automation does

The `regression-artifact-validator` framework runs rule catalogs built from the spec. Its verdicts are `AI_DEFECT`, `DISAGREE`, `AGREE` and `ORACLE_GAP`. None of them is a business or execution certification, and only an authorised reviewer approves expected outcomes. See the [validator README](../../regression-artifact-validator/README.md) and the KT document, section 12.3.

---

# Module 15 – Troubleshooting scenarios

Each scenario gives the symptom, the likely causes, and the first checks. Use **Terminal ID + Sequence Number** to find the messages.

### Scenario 1 – "The customer was charged twice"

- **Story:** the first purchase timed out. The clerk ran the card again and it was approved. The first one had actually been approved by the issuer, but the response was lost.
- **What should have happened:** a TOR for the first purchase, sent before the next transaction (§2.3.1).
- **Check:** Is there a TOR with the first Sequence Number? How many attempts (maximum 3)? Was any response received? Was the late response ignored? Same business day?
- **Test idea:** force a time-out, then run the card again. Verify that the TOR goes first and carries the first Sequence Number.

### Scenario 2 – "The reversal was declined as unmatched"

- **Likely causes:** the Sequence Number changed; the original never reached the host; the original was already reversed (§2.3.1); wrong Approval Number; the amount was not the approved amount after a partial approval (§10.1.2.1).
- **Check:** compare the reversal with the original request **and** its response, field by field.

### Scenario 3 – "Chip transactions at one store started failing after a key change"

- **Check:** the response Download Indicator. `9` means the device's CA Public Key File checksum does not match the host (E30). Check the checksum (E187) and the key load responses `L`, `M`, `X` (E83).

### Scenario 4 – "The pump stopped at $75 when the customer wanted $100"

- **Expected behaviour:** a partial approval (`F`, Approved Amount `000007500`). An automated fuel pump must be set to the approved amount (E6). Not a defect.

### Scenario 5 – "A debit completion keeps being resent"

- **Rules:** a debit completion is processed once only and cannot be reversed. Resend on the next dial attempt or 30 minutes later. Any response ends the retries. Response Code `1` with Decline Code `24` means "already captured": treat it as approved (§10.2.1.2).

### Scenario 6 – "Settlement totals do not match the terminal totals"

- **Likely causes:** TORs or queued completions not sent before settlement; transactions stuck in the Daily Exception Log; offline transactions not forwarded because TORs were still queued; `222222` used by a merchant that is not variable-cut; misunderstanding of the 2:00 p.m. settlement time (§9.3.2).

---

# Module 16 – Practice lab

Mixed questions. Try them all before opening the answers.

**A. Decoding**

1. Decode `3020`, `C020`, `U020`, `E074`.
2. Decode Table 005 `918` and `801`, and Table 031 `06`.
3. Write as field values: $7.05, $120.00, $99,999.99. Which of these Mastercard amounts is impossible: $1,250,000.00?

**B. Counting**

4. A Segment 100 has: Terminal ID of 22 characters, Prompt Code `8020`, 16-digit card, card data `3006`, amount `999`, Sequence Number `000123`, Approval Number `Q1W2E3`, Partial Approval Indicator `1`, all else empty. What is the length?
5. A Mastercard reversal declares `092`. Can it ever be right, whatever the amount?

**C. Verdicts** (FAIL, BLOCKED, REVIEW or PASS?)

6. `NonfuelAmount` = `<RemainingBalance = step 1 Nonfuel Amount − step 1 Approved Amount>`
7. `NonfuelAmount` = `12345678` on a Mastercard
8. Table 031 `00` on a chip-read purchase
9. Approval Number `12345` on a reversal
10. E188 `001` with chip tag `5F34` = `01`
11. A reversal with Segment 130 included

**D. Flows**

12. A $40.00 purchase gets `F` with `000002500`. Give: the remaining balance, the reversal amount, the TOR amount, and the Sequence Number and Approval Number rules for the second payment.
13. A reversal snippet: Prompt Code `8020`, Sequence Number `000002` (the original was `000001`), Approval Number `12345`, Nonfuel Amount `1500` (the original response was `F` with `000001000`). List the defects.

**E. Specialist**

14. Diesel $60.00 and car wash $8.00 on a fleet card: codes, order and amount fields.
15. Which Totals Date gives shift totals and resets them?
16. Can a store approve EBT transactions offline when the line is down?
17. An Interlink purchase reversal includes a PIN block. Verdict?

<details>
<summary>Show answers</summary>

1. `3020` POS authorization only, credit. `C020` mail/phone reversal, credit. `U020` void of merchandise return, credit. `E074` balance inquiry, EBT cash benefits.
2. `918`: contactless magstripe tap on a no-chip terminal. `801`: chip fallback to swipe, PIN capable. `06`: contactless chip only, no contact chip.
3. `705`, `12000`, `9999999`. $1,250,000.00 = `125000000` (9 digits) is impossible (maximum 7 digits; even Amex allows only 8).
4. 3 + 3 + 1 + 22 + 4 + 16 + 4 + 3 + 6 + 6 + 1 = 69. 69 + 17 = **86 → `086`**.
5. No. The largest possible is `090`: 60 + 6 (Approval Number) + 7 (maximum amount) + 17. (This assumes the same 22-character Terminal ID and 16-digit card as in Module 4.)
6. BLOCKED. (And if a length was calculated from a made-up value, that length is FAIL.)
7. FAIL: 8 digits, Mastercard maximum is 7 (E58).
8. REVIEW: `00` is valid but contradicts the chip data, which shows a contact chip reader.
9. FAIL: the Approval Number is fixed at 6 characters (E5).
10. PASS.
11. Not a defect by itself. EMV data is "not required" on reversals, which is not the same as "not allowed". Mark REVIEW if the test case says otherwise.
12. Remaining `1500`. Reversal `2500` (approved amount). TOR `4000` (requested amount). The second payment gets a new Sequence Number and no Approval Number.
13. Sequence Number must be `000001` (E86). Approval Number must be 6 characters (E5). The amount must be `1000`, the approved amount (§10.1.2.1). All three are FAIL.
14. `019` Diesel first, then `102` Car wash. Fuel Purchase Amount `6000`, Nonfuel Amount `800`.
15. `999999`.
16. No. There is no stand-in mode for EBT (§10.5.1.4). If the retailer does store-and-forward anyway, the retailer takes all the risk.
17. FAIL: the PIN block is not included in follow-on transactions (§10.2.5.1), and the purchase reversal does not need a PIN (§10.2.1.3).

</details>

---

## What to read next

| Read | Why |
|---|---|
| [Core-Auth-KT-Session.md](Core-Auth-KT-Session.md) | Slides, FAQ, quiz, glossary and one-page cheat sheet |
| [TC-002173 step-by-step walkthrough](../TC-002172-2176/TC-002173_Step-by-Step_Check_Walkthrough.md) | The full 10-step checklist on a Mastercard fleet test case |
| [ATL105 TD findings explained (sample)](<../../sample/ATL105-TD-Validation-Findings-Explained 1.md>) | Partial approval, split tender and reversal defects explained |
| [Interlink consolidated defect log](../../Interlink%20Debit/Manual%20Validation%20Report/Consolidated_Defect_Log.md) | Debit defects by entry mode |
| [Validator README](../../regression-artifact-validator/README.md) | How the automation framework works |
| [ATL105 2026-4 PDF](../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf) | The source of truth |

*Facts marked [ATL105] were checked against release 2026-4. Facts marked [INDUSTRY] are general knowledge: confirm them with a payments SME before using them as test oracles.*
