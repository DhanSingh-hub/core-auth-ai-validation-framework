# Core Auth – Knowledge Transfer (KT) Session

**Audience:** QE / test engineers with **no payments background**
**Level:** Beginner
**Duration:** 60 minutes (one session) + self-study hands-on
**Primary network:** Mastercard (Visa, Discover and Interlink debit are covered for comparison)

---

## How to use this document

| Part | What it is | Who uses it |
|---|---|---|
| [Part A – Session plan and 10 slides](#part-a--session-plan-and-10-slide-presentation) | Slide content, timing and **speaker notes** | The presenter |
| [Part B – KT document](#part-b--kt-document) | Full reference for every topic | Everyone, after the session |
| [Part C – Hands-on examples](#part-c--hands-on-examples-with-sample-transactions) | Real test data files from this repo, decoded step by step | New joiners (self-study) |
| [Part D – FAQ](#part-d--faq) | Common beginner questions | Everyone |
| [Part E – Quiz and interview questions](#part-e--kt-quiz-and-interview-style-questions) | Self-check with answer key | New joiners, interviewers |
| [Part F – Glossary and cheat sheet](#part-f--glossary-and-one-page-cheat-sheet) | Terms and codes on one page | Everyone |

> **Want more detail?** The companion [Core-Auth-Learning-Guide.md](Core-Auth-Learning-Guide.md) covers every topic step by step for self-study, with worked examples from real repo files, segment-length counting drills, a full chip-data decode, transaction flow examples and practice questions with answers.

### Where the facts come from

Each section marks its source so you know how far to trust it:

| Label | Meaning |
|---|---|
| **[ATL105]** | From the BUYPASS Platform ATL105 Message Format Specifications. The repo's extracted copy is [extracted_text.txt](../../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt) (release 2026-3). Recent validation reports use release **2026-4**. Page numbers differ between releases, so this document cites **section / element / appendix** numbers, which stay stable. |
| **[PSPC]** | From the Conexxus *Payment System Product Codes* v3.7 ([PaymentSystemProductCodes_3.pdf](../../PaymentSystemProductCodes_3.pdf)). |
| **[REPO]** | Seen in this repository (test data, reports, framework code). |
| **[INDUSTRY]** | General payments industry knowledge (ISO 8583, card networks, settlement, fraud). It is **not** taken from a project document, so confirm project-specific details with an SME. |

---

# Part A – Session plan and 10-slide presentation

## Agenda (60 minutes)

| Time | Slide | Topic |
|---|---|---|
| 0:00–0:05 | 1 | Welcome, project overview |
| 0:05–0:12 | 2 | Payments 101: who is involved |
| 0:12–0:20 | 3 | Authorization lifecycle |
| 0:20–0:28 | 4 | Messages: ATL105 and ISO 8583 |
| 0:28–0:34 | 5 | Codes you must know: Prompt Code, product codes, response codes |
| 0:34–0:40 | 6 | When things go wrong: time-outs, reversals, stand-in |
| 0:40–0:45 | 7 | Settlement and fraud checks |
| 0:45–0:52 | 8 | Test strategy and automation framework |
| 0:52–0:57 | 9 | Live walkthrough: one real test data file |
| 0:57–1:00 | 10 | Common issues, quiz, next steps |

---

### Slide 1 – Welcome: What is Core Auth?

**On the slide**
- Core Auth = the system that answers *"Can this card pay for this purchase right now?"*
- Our transactions use **ATL105**, Fiserv's BUYPASS terminal-to-host message format
- Our team's job: **validate AI-generated test artifacts** (requirements → scenarios → test cases → test data) against the ATL105 specification
- First focus area: **Mastercard Credit Purchase**

**Speaker notes**
> "Welcome. Over the next hour you don't need to become a payments expert. You need to be able to open a test data file and know what every field means and whether it is correct.
> Core Auth is the authorization platform. When someone taps or inserts a card at a fuel pump or a shop counter, the terminal sends a message to the BUYPASS host. The host decides, often by asking Mastercard and the card's bank, and sends back approved or declined. That round trip usually takes one to three seconds.
> An AI pipeline generates our test requirements, scenarios, test cases and test data. Our team checks them independently against the ATL105 specification. We do **not** trust what the AI says. We check the spec and record every defect with a page or section reference.
> Keep one question in mind all session: *'If I sent this message to the host, would it be accepted, and would it prove what the test case claims?'*"

---

### Slide 2 – Payments 101: The five players

**On the slide**
```
 Cardholder ──card──► Merchant (POS / pump)
                          │  ATL105 request
                          ▼
                    BUYPASS host (Fiserv)  ◄── "acquirer processor"
                          │  network message (ISO 8583 based)
                          ▼
                    Card network (Mastercard / Visa / Discover)
                          │
                          ▼
                    Issuer (cardholder's bank) ── approves or declines
```

**Speaker notes**
> "Five players. The **cardholder** owns the card. The **merchant** owns the terminal. The **acquirer** is the merchant's bank; BUYPASS is the processing platform on that side. The **network**, for example Mastercard, routes messages between acquirers and issuers. The **issuer** is the bank that gave the customer the card. It holds the money and makes the final decision.
> Our messages travel from the terminal to BUYPASS. That first hop is ATL105, and almost everything we test sits on it. What happens after BUYPASS is the network side, which is ISO 8583 based. We need to understand it, but we don't build those messages ourselves."

---

### Slide 3 – Authorization transaction lifecycle

**On the slide**
1. Card read (chip, tap, swipe, keyed)
2. Terminal builds **ATL105 request**, starts **30-second timer**
3. Host validates → routes to network → issuer decides
4. **Response**: Response Code + Approval Number (6 chars) or Decline Code
5. Follow-ups: **completion**, **reversal/void**, **return**, **time-out reversal (TOR)**
6. End of day: **Totals / settlement**

**Speaker notes**
> "Every test case is one of these steps, or a chain of them. A single-file test case is usually one request. A multi-step case, such as 'purchase then reversal', has one file per step: `step1.purchase.json`, `step2.reversal.json`.
> Two things link the steps. The **Sequence Number** is the same on the original and its reversal. The **Approval Number** comes back in the step 1 response and must be copied into step 2. That's why you'll see placeholders like `<ApprovalNumber from step 1 response>`. They are filled in at run time."

---

### Slide 4 – Messages: ATL105 vs ISO 8583

**On the slide**

| | ATL105 (our side) | ISO 8583 (network side) |
|---|---|---|
| Between | Terminal ↔ BUYPASS host | Host ↔ card network ↔ issuer |
| Structure | **Segments** (100, 101, 102, 111, 130 …) of fields separated by Field Separators | **MTI** + **bitmap** + numbered **Data Elements** (DE2, DE4 …) |
| Type of transaction | **Prompt Code** = Transaction Type (1 char) + Card Type (3 chars) | MTI (0100, 0200, 0400 …) + Processing Code (DE3) |
| Result | **Response Code** (Element 83, 1 char) | DE39 (2 chars, e.g. `00`) |

**Speaker notes**
> "ISO 8583 is the world standard for card messages, and each network has its own dialect. ATL105 is BUYPASS's own format between terminal and host. It is built from segments. Segment 100 is the standard data and is always present. Segment 111 holds 'variable information' such as entry mode tables. Segment 130 holds EMV chip data. Segments 101 and 102 carry fleet and product data.
> When you see a test data JSON, you are looking at a **readable version of an ATL105 message**. On the wire, fields are separated by a separator character, and the **Segment Length** counts every character plus every separator. Segment length errors are one of the most common defects we find."

---

### Slide 5 – Codes you must know

**On the slide**
- **Prompt Code** `0020` = `0` POS Purchase + `020` Credit
- Transaction types: `0` purchase · `3` auth only · `7` return · `8` reversal · `S` cancellation · `Z` time-out reversal · `9` special (totals)
- Card types: `020` credit · `011` debit · `080` Mastercard fleet
- **Response Code (E83):** `0` approved purchase · `2` approved auth only · `F` partial approval · `1` declined · `S` declined, retry
- **Product codes (Segment 102, ATL105 Appendix F):** 3 digits: `001` unleaded · `019` diesel · `102` car wash · `400` general merchandise · `955` cash back

**Speaker notes**
> "The first character of a Prompt Code tells you *what* is happening; the last three tell you *which card type*. Read every test case name and check it agrees with the Prompt Code. A 'reversal' test must have an `8` (or `Z` for a time-out reversal).
> A trap for beginners: Response Code `1` means **declined** for a financial transaction. It means approved only for a communications test. When a decline happens, the **Decline Code** (Element 26) tells you why.
> Product codes tell the host *what* was bought, which matters for fleet cards that may only be allowed to buy fuel. In Segment 102 they come from ATL105 Appendix F. The similar Conexxus PSPC list is used by ATL105 only for the host-based purchase restriction returned on enhanced fleet EMV responses."

---

### Slide 6 – When things go wrong: time-outs, reversals, stand-in

**On the slide**
- No response in **30 s** → terminal queues a **TOR** (Transaction Type `Z`)
- TOR is sent **before the next transaction** from the **same device**
- Max **3** TOR attempts, at most one every 30 s, same business day
- Any host response (approve or decline) completes the TOR
- Auth-only holds are removed with a **cancellation** (`S`), not a TOR
- **Stand-in:** someone else decides when the decision-maker is unreachable

**Speaker notes**
> "Here's the danger. The customer's card may have been charged, but the terminal never heard back. The terminal must therefore tell the host 'please undo whatever you did'. That message is the time-out reversal. Section 2.3 of ATL105 has the rules, and 2.3.4 summarises them. They come up in interviews and in our test cases: 000423, 000426 to 000430 are TOR scenarios.
> Stand-in means an approval is given by someone other than the issuer when the issuer is down. The network can do it ('STIP'), and some merchant systems can approve offline and 'store and forward'. ATL105 says plainly that EBT has no stand-in mode."

---

### Slide 7 – Settlement and fraud checks

**On the slide**
- **Authorization** = permission (a hold). **Settlement** = the money actually moves
- ATL105 Totals: `999999` shift read & reset, `222222` read & cut settlement
- Response carries **Settlement Date** (Element 119)
- Fraud controls we can see in the data: **EMV cryptogram** (tag 9F26), **PIN block**, **AVS**, expiry, Luhn check digit, entry mode vs terminal capability

**Speaker notes**
> "Authorization only reserves money. Settlement is the end-of-day process where totals are agreed and funds move from issuer to merchant. ATL105 handles this with Totals requests, prompt codes beginning with `9`.
> Fraud: we don't run the fraud engines, but our test data must contain realistic fraud-relevant fields. A common defect is a terminal that says 'I have no chip reader' in one table while another table says it has one. The issuer's risk systems would treat that as suspicious, and the test proves nothing."

---

### Slide 8 – Test strategy and automation framework

**On the slide**
- Artifact chain: **BR → TS → TC → TD** (requirement → scenario → test case → test data)
- Manual 10-step checklist per test case (purpose → fields → codes → lengths → chip → steps → citations → verdict)
- Verdicts: **FAIL**, **BLOCKED**, **REVIEW**, **PASS**
- `regression-artifact-validator`: Java + Maven + Cucumber, run with `framework.ps1`
- Automated verdicts: `AI_DEFECT`, `DISAGREE`, `AGREE`, `ORACLE_GAP`

**Speaker notes**
> "Two layers. The manual layer: a QE opens the test case and test data and applies the 10-step checklist. You'll see it in the TC-002173 walkthrough. The automated layer: the Java framework runs rule catalogs built from the spec across thousands of cases.
> Key principle: the framework never *approves* anything. `ORACLE_GAP` means 'we don't yet have an independent expected answer'. Only an authorised reviewer can approve an expected outcome."

---

### Slide 9 – Live walkthrough: one real file

**On the slide**
- Open `test_data/TD-TC-000422.step1.purchase.json`
- Decode: Prompt Code `0020`, card `51…`, amount `1500` = $15.00, entry mode `051` (chip)
- Count Segment 100 length: 64 characters + 17 separators = **081** ✅
- Spot the defect: `EMVCardSequenceNumber` = `25` (must be 3 digits, and chip tag 5F34 says `01`)

**Speaker notes**
> "Let's do it live, following Part C, Example 1. Open the file in VS Code and select a value; the status bar shows how many characters are selected. That's how we count lengths. We'll find one confirmed rule break and one inconsistency, so you can see the method works on real files."

---

### Slide 10 – Common issues, quiz and next steps

**On the slide**
- Top defects: wrong segment length · wrong field width (E188) · placeholder values · inconsistent entry mode/capability · wrong spec page cited · reused/random values
- Quick quiz: 5 questions (Part E)
- Homework: Part C Examples 2–4, then review one TC on your own
- Contacts: QE lead / SME for spec questions (fill in below)

**Speaker notes**
> "These are the defects we keep finding. Learn them and you'll catch most problems in your first week. Now five quick questions.
> Homework: work through Part C on your own and bring questions to the next stand-up."

---

# Part B – KT document

## 1. Project overview

### 1.1 What Core Auth does [INDUSTRY + ATL105]
Core Auth is the **card authorization** side of payment processing: it receives a request from a point-of-sale (POS) device or fuel pump, decides whether to approve it (on its own or by asking the card network and issuer), and returns a response. The terminal-to-host interface is the **BUYPASS Platform ATL105** message format.

ATL105 supports many industries (§4): general retail, hospitality, supermarket, mail order, utilities, and **petroleum**. Petroleum is why fuel, fleet cards and product codes appear so often.

### 1.2 What *this repository* does [REPO]
This repo is a **test validation framework**. An AI solution generates test artifacts. This team independently validates them.

```
ATL105 spec ──► AI pipeline ──► BR  (business requirement)
                               ──► TS  (test scenario)
                               ──► TC  (test case, e.g. TC-002173)
                               ──► TD  (test data, e.g. TD-TC-002173.step1.purchase.json)
                                          │
                     QE manual review ◄───┤
           regression-artifact-validator ◄┘   (automated rules)
                                          │
                                          ▼
                         Validation reports + defect logs (md files/, Interlink Debit/)
```

| Folder | Purpose |
|---|---|
| [test_data/](../../test_data/) | ~1,700 JSON test data files, one per request message (`TD-TC-<id>[.stepN.<action>].json`) |
| [regression-artifact-validator/](../../regression-artifact-validator/) | Java/Maven validation engine, ATL105 spec pack, rule catalogs |
| [md files/](../) | Manual validation reports per TC batch |
| [Interlink Debit/](../../Interlink%20Debit/) | Manual validation of the Interlink debit catalog by entry mode |
| [sample/](../../sample/) | Example reports showing the expected report format |
| [Mastercard_Credit_Purchase_FR_Matrix (1) 1.xlsx](<../../Mastercard_Credit_Purchase_FR_Matrix (1) 1.xlsx>) | Functional requirement matrix for Mastercard Credit Purchase |

**Current state** (from the [validator README](../../regression-artifact-validator/README.md)): 49 ATL105 segments with 601 catalogued rules, all still in progress. Mastercard Credit Purchase has 168 of 189 in-scope BRs trained through BR → TS → TC → TD chains.

---

## 2. Authorization transaction lifecycle

### 2.1 Step by step [ATL105 §2.3, INDUSTRY]

```
 Terminal                         BUYPASS host                 Network / Issuer
    │ 1. Read card                     │                              │
    │ 2. Build ATL105 request          │                              │
    │    start 30 s timer              │                              │
    │ ───────── request ─────────────► │ 3. Validate format, terminal │
    │                                  │    route by card type        │
    │                                  │ ───── auth request ────────► │ 4. Check funds,
    │                                  │                              │    fraud, card status
    │                                  │ ◄──── auth response ──────── │
    │ ◄──────── response ───────────── │ 5. Map to ATL105 response    │
    │ 6. Print receipt / prompt        │                              │
    │                                  │                              │
    │ … later: completion / reversal / return / TOR                   │
    │ … end of day: Totals request ──► │ 7. Settlement                │
```

### 2.2 Transaction types you will meet [ATL105 Appendix G]

| Code | Name | Plain English |
|---|---|---|
| `0` | POS Purchase/Capture | A normal sale. Money is captured. |
| `3` | POS Authorization Only | Hold money (e.g. pre-auth at a pump), no capture yet |
| `4` / `5` | Customer-activated Purchase / Auth Only | Same, but at an unattended device (e.g. pay-at-pump) |
| `6` / `B` / `C` | Mail/Phone purchase / auth only / reversal | Card-not-present |
| `7` | Merchandise return | Refund |
| `8` | Purchase reversal | Void / undo a purchase |
| `A` | Account verification | Check the card is valid, no amount |
| `E` | Balance inquiry | How much is available |
| `S` | Cancellation | Cancel an **auth-only** hold |
| `U` | Void of a merchandise return | Undo a refund |
| `Z` | Time-out reversal (TOR) | Undo a transaction whose response never arrived |
| `9` | Special | Totals, downloads, communications test, e-mail |

**Mastercard-specific note [ATL105 Appendix G]:** BUYPASS sends Authorization / Completion / Auth Cancellation to Mastercard as **Preauthorization** (chargeback protection 30 calendar days). Sale / Sale Reversal / Return / Void of Return are sent as **Final Authorization** (7 calendar days).

### 2.3 Partial approval [ATL105 §10.1.2.1]
- The terminal says "I support partial approval" with **Partial Approval Indicator = `1`** (Element 121).
- If the card has less money than requested, the host returns **Response Code `F`** and the smaller **Approved Amount** (Element 6, 9 digits, zero-filled).
- The terminal must ask for the **remaining balance** with another payment (split tender), using a **new** Sequence Number.
- A reversal of a partially approved transaction must carry the **approved** amount. Partial reversals are not supported.

---

## 3. ISO 8583 message flow

### 3.1 Why it matters [INDUSTRY]
Card networks (Mastercard, Visa, Discover) exchange messages in **ISO 8583**-based formats. BUYPASS converts our ATL105 request into the network's format and converts the answer back. We test the ATL105 side, but interviews and production troubleshooting often use ISO 8583 vocabulary.

### 3.2 Anatomy of an ISO 8583 message [INDUSTRY]
```
[ MTI ][ Bitmap ][ DE2 ][ DE3 ][ DE4 ] … [ DE55 ]
  │        │
  │        └─ which data elements are present (64 or 128 bits)
  └─ Message Type Indicator: version + class + function + origin
```

| MTI | Meaning |
|---|---|
| 0100 / 0110 | Authorization request / response (dual message – credit) |
| 0200 / 0210 | Financial request / response (single message – typically PIN debit) |
| 0220 | Financial advice (e.g. completion after pre-auth) |
| 0400 / 0410 | Reversal request / response |
| 0420 / 0430 | Reversal advice / response |
| 0800 / 0810 | Network management (sign-on, echo test, key exchange) |

| Common DE | Field | ATL105 equivalent (approximate) |
|---|---|---|
| DE2 | Primary Account Number (PAN) | Element 2 Account Number |
| DE3 | Processing code | Transaction Type in Prompt Code |
| DE4 | Amount | Nonfuel / Fuel Amount |
| DE11 | System Trace Audit Number (STAN) | Element 86 Sequence Number (similar role) |
| DE14 | Expiry date | Card Discretionary Data / expiry |
| DE22 | POS entry mode | Table 005 in Segment 111 |
| DE35 | Track 2 data | Card Discretionary Data |
| DE38 | Authorization ID response | Element 5 Approval Number |
| DE39 | Response code | Element 83 Response Code (+ Element 26 Decline Code) |
| DE41 / DE42 | Terminal ID / Merchant ID | Element 102 Terminal Identifier |
| DE52 | PIN data | Encrypted PIN Block |
| DE55 | EMV chip data (ICC) | Segment 130 EMV Chip Data |

> ⚠️ The mapping column is a **learning aid**, not an official BUYPASS mapping. Confirm the exact host conversion with an SME.

### 3.3 ATL105 message structure [ATL105 §11, §12]

| Segment | Name | When present |
|---|---|---|
| **100** | Standard Message Data | Always (financial requests) |
| **101** | Fleet Data | Fleet cards (odometer, vehicle no.) |
| **102** | Product Code Data | Product detail (codes from ATL105 **Appendix F**) |
| **111** | Variable Information Data | Entry mode (Table 005), terminal capability (Table 031) and more |
| **130** | EMV Request Data | Chip/contactless chip transactions (**not required** on reversals, §10.14.2.4) |

Key header fields:
- **Message Format Version Identifier** = `ATL105` (Element 55)
- **Number of Segments** = count of segments present (Element 63)
- **Segment Length** = all characters in the segment **plus** every Field Separator (Element 84, §12.1). If a field is empty, its separator is **still sent**.

---

## 4. Card network interaction

### 4.1 Mastercard (primary focus)

| Topic | Detail | Source |
|---|---|---|
| Card numbers | Start with **51–55** (and 2221–2720 range) | INDUSTRY (ATL105 Element 2 refers to the BUYPASS IIN Reference Manual for ranges) |
| Check digit | Last digit passes the **Luhn** check | INDUSTRY |
| Card type codes | `020` Credit, `080` Mastercard Fleet | ATL105 Appendix E |
| Authorizer code | `03` = MasterCard / Credit | ATL105 Appendix C |
| Amount max | **7 digits** (`9999999` = $99,999.99). Only Amex allows 8 | ATL105 Element 58 |
| Pre-auth vs final | Auth/Completion = Preauthorization; Sale/Reversal/Return = Final Authorization | ATL105 Appendix G |
| Chip AID | `A0000000041010` = Mastercard credit/debit; `A0000000042203` = Mastercard US common debit | INDUSTRY |
| Network | Mastercard's authorization network (Banknet); clearing via GCMS | INDUSTRY |

### 4.2 Comparison with other networks [INDUSTRY unless marked]

| | Mastercard | Visa | Discover | Interlink (Visa PIN debit) |
|---|---|---|---|---|
| PAN starts with | 51–55, 2221–2720 | 4 | 6011, 644–649, 65 | 4 (Visa debit cards) |
| Message style | Dual message (auth + clearing) | Dual (BASE I + BASE II) | Dual | **Single message** (auth = financial) |
| Typical CVM | Signature / no-CVM / PIN | Signature / no-CVM / PIN | Signature / no-CVM / PIN | **PIN** required |
| In this repo | MC Credit Purchase, MC Fleet (TC-002172–2176) | Visa-specific validators exist (e.g. Appendix U digital wallet) | Decline code `FZ` (DSCV invalid PIN) in Appendix H [ATL105] | [Interlink Debit report](../../Interlink%20Debit/Manual%20Validation%20Report/Interlink_Debit_Manual_Validation_Report.md) |

**Why "dual vs single" matters for testing:** credit (dual message) authorizes first and settles later. PIN debit (single message) moves the money in one go. Reversal and TOR behaviour therefore differ. For example, ATL105 §2.3.4: *"A TOR is not supported for a debit completion."*

---

## 5. Product codes: ATL105 Appendix F and Conexxus PSPC [ATL105 §12.3, App. F, App. K; PSPC]

### 5.1 What they are
A **3-digit code** for **what was purchased**. Mainly used in petroleum and convenience retail. There are two related lists, used in different places:

| List | Where ATL105 uses it |
|---|---|
| **ATL105 Appendix F**, "Valid Payment Systems Product Codes" | Element 77 Product Code in **Segment 102 – Product Code Data** (request) |
| **Conexxus PSPC** (Payment System Product Codes) | Segment 112, Table 034 **Host-based Purchase Restriction** (response), for Visa Fleet EMV 2.0 and MasterCard Enhanced Fleet EMV only (App. K-27) |

Many numbers are the same in both lists, but not all. Example: `035` is "Other fuel (nontaxable)" in Appendix F but a deprecated biodiesel code in PSPC v3.7. **Validate Segment 102 codes against Appendix F.**

### 5.2 Appendix F code ranges

| Range | Category | Examples |
|---|---|---|
| 001–099 | Motor fuel | `001` Unleaded (88 octane or less), `002` Unleaded Plus, `019` Diesel, `026` E-85 |
| 100–149 | Automotive products / services | `102` Car wash, `103` Oil change |
| 150–174 / 175–224 | Aviation fuel / products and services | |
| 225–249 / 250–299 | Marine fuel / products and services | |
| 300–399 | Other fuel | |
| 400–599 | Merchandise | `400` General merchandise, `401` General ice, `411` Cigarettes |
| 600–899 | Reserved, debit surcharge, proprietary and FSA/HRA codes | |
| 900–949 | Negative codes | `900` Discount 1, `905` Coupon 1, `913` Split tender |
| 950–999 | Administrative | `950` Tax 1, `955` Cash back, `956` Cash back fee |

**Watch out:** "deprecated" is a Conexxus PSPC idea. For Segment 102, check that the code exists in Appendix F, that fuel products come first, and that there are at most 10 products (§12.3).

### 5.3 Why testers care
- **Fleet cards** often restrict purchases (e.g. fuel only). Product codes drive approve/decline.
- The **product amounts** must add up to Fuel + Nonfuel + Tax + Cash in Segment 100 (§12.3).
- Segment 102 has its own **length-counting rule**: `\` delimiters follow quantity and unit price, and a Field Separator follows only certain fields (§12.3). See defect FL-02 in [TC-002173 walkthrough](../TC-002172-2176/TC-002173_Step-by-Step_Check_Walkthrough.md).

Example from TC-002173, Segment 102: Service Level `F` (full serve), product `400` (General Merchandise), amount `1500`.

---

## 6. Request and response codes

### 6.1 Request: the Prompt Code (Element 78) [ATL105 Appendix G + E]
```
Prompt Code  =  Transaction Type (1)  +  Card Type (3)
   0020      =        0 Purchase      +     020 Credit
   8080      =        8 Reversal      +     080 Mastercard Fleet
   Z020      =        Z Time-out rev. +     020 Credit
```

### 6.2 Request: entry mode and terminal capability (Segment 111) [ATL105 Appendix I, J]

**Table 005 – POS Entry Mode** (3 chars = 2-digit mode + 1-digit PIN capability):

| Mode | Meaning | | PIN digit | Meaning |
|---|---|---|---|---|
| `01` | Manual / keyed | | `1` | PIN entry capable |
| `05` | EMV contact chip | | `8` | Contactless magstripe reader, no chip |
| `07` | EMV contactless chip | | | |
| `90` / `02` | Magnetic stripe | | | |
| `91` | Contactless magnetic stripe | | | |
| `79` / `80` | Chip fallback | | | |
| `10` | Credential on file | | | |
| `82` | Contactless mobile device | | | |

Example: `051` = chip contact + PIN capable.

**Table 031 – Terminal Capability**: `12` = hybrid reader (contact + contactless chip), `07` = contactless magstripe only. *"Once certified, the respective terminal capability values do not change regardless of the POS Entry Mode."*

### 6.3 Response: the main fields [ATL105 §11, Chapter 13]

| Element | Name | Size | Notes |
|---|---|---|---|
| 83 | **Response Code** | 1 | Overall result |
| 5 | Approval Number | 6 | Needed later for reversals |
| 6 | Approved Amount | 9 | Zero-filled. Important for partial approval |
| 26 | Decline Code | 2 | *Why* it was declined |
| 7 | Authorizer Code | 2 | Who decided (e.g. `03` MasterCard) |
| 8 | Authorizer Response Code | 2 | Authorizer's own code |
| 119 | Settlement Date | 4 | When money settles |
| 101 | Terminal Display/Printer Message | 31 | Up to 3 lines |

### 6.4 Response Code values (Element 83) – the important ones [ATL105]

| Code | Meaning |
|---|---|
| `0` | Approved – Purchase/Capture |
| `1` | Approved – Communications test / **Declined – all other transactions** |
| `2` | Approved – Authorization only |
| `3` | Approved – Authorization only with AVS |
| `4` | Approved – Purchase/Capture with AVS |
| `5` | Approved – Totals |
| `F` | **Approved – Partial approval** |
| `S` | Declined – Retry the transaction |

### 6.5 Decline Codes needing action (Appendix H) [ATL105]

| Code | Authorizer | Display | Meaning |
|---|---|---|---|
| `2D` | HOST | INVALID PIN | Re-enter PIN |
| `FZ` | DSCV (Discover) | INVALID PIN | Incorrect PIN |
| `4I` | AR | PLEASE RETRY | Transaction timed out – resubmit |
| `6C` | DIAL | TRY AGAIN | Transaction timed out – resubmit |
| `K=` | Visa | NOT APPROVED | Stop recurring payments |

### 6.6 ISO 8583 DE39 codes – for interviews [INDUSTRY]
`00` approved · `05` do not honour · `10` partial approval · `14` invalid card number · `41`/`43` lost/stolen – pick up · `51` insufficient funds · `54` expired card · `55` incorrect PIN · `57` transaction not permitted · `61` exceeds amount limit · `91` issuer unavailable · `96` system malfunction.

---

## 7. Time-out handling and reversals [ATL105 §2.3]

### 7.1 Time-out rules
- The terminal/controller waits **30 seconds**. No answer, or a late answer, is a **time-out**. A late response is **ignored**.
- After **more than three consecutive time-outs** (IP), the line is marked **down** and a communications test is sent every 30 s until the host answers.

### 7.2 Time-out Reversal (TOR) – summary rules (§2.3.4)
1. Never send a TOR **before** the 30-second timeout expires.
2. Send it from the **same device** as the original.
3. Queue it and send it **ahead of the next financial transaction** from that device. If there is none, send it before the settlement request.
4. Never attempt more than **3 times**. Throttle to **one every 30 seconds** if several are queued.
5. **Any** host response (approve or decline) completes the TOR. Only another timeout does not.
6. TOR is for **financial** transactions only. An **auth-only** hold is removed with a **Cancellation** (`S`).
7. TOR is **not supported for a debit completion**.
8. Same **business day** as the original.
9. For a completion: finish the TOR before resending the completion, otherwise you risk voiding the resubmission.

### 7.3 Reversal vs TOR vs Cancellation

| | Purchase Reversal (`8`) | Time-out Reversal (`Z`) | Cancellation (`S`) |
|---|---|---|---|
| Why | Merchant/customer cancels a completed sale | Response never arrived | Release an auth-only hold |
| Knows Approval Number? | **Yes** (copied from step 1 response) | **No** (no response received) | Yes |
| Sequence Number | **Same** as original | Same as original | Same as original |
| Chip segment 130 | Not required (§10.14.2.4) | Not required | – |

### 7.4 Test scenarios in this repo [REPO]
`TD-TC-000423`, `000426`–`000430` cover purchase → TOR. `000429` adds **step3.next-transaction** (TOR sent before next sale). `000430` adds **step3/step4.tor-retry** (retry limits).

---

## 8. Stand-in processing

| Type | Who decides | When | Source |
|---|---|---|---|
| **Network stand-in (STIP)** | Card network on behalf of the issuer, using issuer-set limits | Issuer is down or slow | INDUSTRY |
| **Host stand-in** | Processor host using local rules/limits | Network/issuer unreachable | INDUSTRY – confirm whether/how BUYPASS does this with SME |
| **Merchant offline / Store-and-Forward (SAF)** | Merchant system approves offline and forwards later | Line to BUYPASS is down | ATL105 §2.3.1: offline transactions are forwarded **only after all queued TORs get a valid response** |
| **EBT** | – | – | ATL105 §10.5.1.4: **no stand-in mode for EBT**. Retailer assumes all risk for SAF EBT |

**Testing ideas:** offline approval followed by forwarding; ordering TOR vs SAF; floor limits; retailer risk messages.

---

## 9. Settlement overview

### 9.1 Authorization vs clearing vs settlement [INDUSTRY]
```
Authorization  → "Yes, hold $15"           (real time, seconds)
Clearing       → "Here is the final $15"  (batch, transaction details exchanged)
Settlement     → money moves issuer → network → acquirer → merchant (usually T+1/T+2)
```

### 9.2 Settlement in ATL105 [ATL105 Chapter 9, §11.4]
- **Host capture**: the host records each approved purchase (most credit/debit purchases).
- **Terminal capture** (e.g. restaurant credit with tips): sales stay in the terminal batch as auth-only, are tip-adjusted, then uploaded as Purchase/Capture **with the original approval number**.
- **Totals Requests** (Transaction Type `9`):
  - `999999` – **Shift Read and Reset** (after a batch upload)
  - `222222` – **Read and Cut Settlement** (end of business day)
- Responses: `5` approved totals; other codes for totals with e-mail/proprietary data pending.
- Every financial response carries **Settlement Date** (Element 119).
- Queued **TORs must be sent before** the settlement request.

---

## 10. Fraud checks

| Check | What it does | Where it appears in our data | Source |
|---|---|---|---|
| Luhn check digit | Catches typos in card numbers | Account Number | INDUSTRY |
| Expiry date | Expired cards declined | Card Discretionary Data (`MMYY` keyed; `YYMM` on follow-on) | ATL105 §10.1.8.2 |
| Service code | `2xx` = chip card. A swipe of a chip card should fall back with care | Track 2 data | INDUSTRY |
| **EMV cryptogram (ARQC)** | Card proves it is genuine for this transaction | Segment 130, tag `9F26` | INDUSTRY / ATL105 Appendix R |
| TVR / CVM results | Terminal's risk results | Tags `95`, `9F34` | INDUSTRY |
| PIN (DUKPT 3DES) | Proves cardholder identity | Encrypted PIN Block | ATL105 §6 |
| AVS | Billing address check (card-not-present, pay-at-pump ZIP) | Response codes `3`, `4` | ATL105 Element 83 |
| Entry mode vs capability | Chip card swiped on chip terminal = suspicious fallback | Table 005 vs Table 031 | ATL105 Appendix I, J |
| Velocity / limits | Too many/too large transactions | Issuer / network side | INDUSTRY |
| Tokenization (TransArmor) | Replaces PAN with token | Transaction Type `T`, Response `K` | ATL105 |

---

## 11. Key APIs and downstream systems

### 11.1 Known from the spec and repo

| System / interface | Role | Source |
|---|---|---|
| POS device / fuel pump / customer host-controller | Builds ATL105 requests, manages TOR queue | ATL105 §2.3 |
| **BUYPASS host** | Validates, routes, answers. Assigns Terminal IDs | ATL105 Element 102 |
| Authorizers (Appendix C) | E.g. `03` MasterCard credit | ATL105 |
| Card networks / issuers | Final decision | INDUSTRY |
| TransArmor | Tokenization / encryption service | ATL105 Appendix AA |
| EMV CA Public Key download | Keys for chip validation (checksum in Segment 130) | ATL105 Appendix S |
| Confluence (BUYPASS Development page) | Spec source, fetched read-only by `FetchConfluencePage` | REPO |
| AI test-generation pipeline | Produces BR/TS/TC/TD + `traceability_matrix_full.json` | REPO |

### 11.2 To fill in with your SME

| Question | Answer |
|---|---|
| Internal service/API names between terminal gateway and BUYPASS host | _TBD_ |
| Test environment / simulator endpoints | _TBD_ |
| Card simulator for partial-approval / decline triggers | _TBD_ |
| Real test Terminal IDs (placeholders currently use state code `72` = Yukon) | _TBD_ |
| Fraud / risk engine names | _TBD_ |
| Logging / monitoring tools for production issues | _TBD_ |
| Escalation contacts (SME, BUYPASS) | _TBD_ |

---

## 12. Test strategy and automation framework

### 12.1 What we test [REPO]
We do **not** execute against a live host here. We validate that **AI-generated artifacts are correct and traceable** against the ATL105 spec.

| Level | Question |
|---|---|
| BR | Is the requirement really in the spec? Is the citation right? |
| TS | Does the scenario cover the requirement (positive + negative)? |
| TC | Does the case prove the scenario? Are expected results right? |
| TD | Would the message be accepted, and does it match the TC? |
| Traceability | Can every TD be traced back to TC → TS → BR? |

### 12.2 Manual 10-step checklist [REPO – see TC-002173 walkthrough]

| Step | Check |
|---|---|
| 0 | Use the right spec release (2026-4) |
| 1 | Understand the TC purpose: card, transaction, entry mode |
| 2 | Right files, one per step; traceability matrix finds them |
| 3 | Each field: length, type, allowed values, empty/filled |
| 4 | Codes agree with each other (Prompt Code, Table 005, Table 031, service code) |
| 5 | **Segment lengths** (count characters + separators) |
| 6 | Card and chip data (brand, Luhn, expiry, EMV tags agree with message) |
| 7 | Steps belong together (same card, terminal, sequence no., amount) |
| 8 | Spec page/section references are correct |
| 9 | Verdict |
| 10 | Write findings: Where / Generated / Expected / Rule / Fix |

**Verdicts:** **FAIL** (breaks a spec rule) · **BLOCKED** (placeholder text instead of a value) · **REVIEW** (acceptable, needs SME/client confirmation) · **PASS**.

### 12.3 Automation framework [REPO]

| Item | Detail |
|---|---|
| Language/build | Java (JDK 26 target), Maven, JUnit 5, **Cucumber** BDD features |
| Entry point | [framework.ps1](../../regression-artifact-validator/framework.ps1) with tasks in `framework-tasks.json` |
| Rule engine | `com.coreauth.validator.canonical.*`: one oracle/validator per ATL105 appendix (e.g. `AppendixJPosEntryModeOracle`, `AppendixFProductCodeOracle`) |
| Unified runner | `AiUnifiedValidationRunner`: one canonical "envelope" per test case |
| Contract | Producer-neutral schemas in `contract/` (`vocabulary.json`, `canonical-anchor.schema.json`) |
| Spec pack | `specifications/ATL105/` (rule catalogs, validation workbook, reports) |

Common commands (from `regression-artifact-validator/`):
```powershell
.\framework.ps1 -List                     # list tasks
.\framework.ps1 -Task structure           # repository structure checks
.\framework.ps1 -Task test -Tests 'VisaEstimatedIncrementalAuthorizationValidatorTest'
mvn -Dtest=RunCucumberTest test           # run Cucumber features
```

Automated verdicts:

| Verdict | Meaning |
|---|---|
| `AI_DEFECT` | Structural/declaration defect found in the AI artifact |
| `DISAGREE` | Response family wrong / mismatch with an approved outcome |
| `AGREE` | Full agreement with an independently approved outcome |
| `ORACLE_GAP` | No independent expected result exists yet. Needs reviewer |

> Golden rule: **only a human reviewer approves expected outcomes**. The tool never infers approval. Crosswalks matched by wording only stay `REVIEW_REQUIRED`.

---

## 13. Critical business validations

| # | Validation | Rule | Source |
|---|---|---|---|
| 1 | Segment Length is correct | Characters + all separators (empty fields still have a separator) | ATL105 §12.1, Element 84 |
| 2 | Amount width | Max 7 digits (8 for Amex only) | Element 58 |
| 3 | Approval Number | Empty on purchase; exactly 6 chars on reversal, from step 1 response | Element 5 |
| 4 | Sequence Number | 6 digits; **same** on reversal; **new** on split tender | Element 86 |
| 5 | Reversal of partial approval | Must use the **approved** amount, not the original | §10.1.2.1 |
| 6 | Entry mode vs terminal capability | Must not contradict (e.g. `018` with `12` is wrong) | Appendix I, J |
| 7 | Chip data on reversal | EMV data is **not required** on reversals | §10.14.2.4 |
| 8 | EMV Card Sequence Number | **Fixed 3 digits**, zero-padded (`001`) | Element 188 |
| 9 | EMV additional info, indicator `001` | Only `EMVYES` / `EMVNOT` | Element 118, Appendix T-1 |
| 10 | Follow-on expiry format | Account + `=` + expiry **YYMM** | §10.1.8.2 |
| 11 | Terminal ID | Assigned by BUYPASS, max 22. Positions 3–4 = state code | Element 102, Appendix D |
| 12 | Number of Segments | Equals segments actually present | Element 63 |
| 13 | EMV amount tag 9F02 | Equals message amount | INDUSTRY |
| 14 | TOR rules | 30 s, same device, max 3, before next transaction | §2.3.4 |
| 15 | Product codes | Valid Appendix F code; fuel first; product amounts add up to the Segment 100 amounts | Appendix F, §12.3 |

---

## 14. Common production issues and troubleshooting

The first part is **real defect patterns from this repo**. The second is **typical production issues** [INDUSTRY].

### 14.1 Defects found in AI-generated test data [REPO]

| Pattern | Example | Where seen |
|---|---|---|
| Wrong segment length | Seg 102 declared `033`, should be `029` | TC-002173 FL-02 |
| Wrong fixed width | EMV Card Seq No `01` instead of `001` | TC-002173 FL-03, Interlink D-03 |
| Random filler in coded field | 984 random chars instead of `EMVYES` | TC-002173 FL-04, Interlink D-04 |
| Placeholder text sent as value | `<RemainingBalance = …>` | TC-001870 |
| Impossible amount | 8-digit Mastercard amount | TC-001870, TC-001871 |
| Contradicting codes | Table 005 `018` + Table 031 `12` | TC-001869 |
| Placeholder terminal | State code `72` = Yukon | Many |
| Wrong spec page cited | p.548 (2026-3) cited against 2026-4 | Many |
| Broken traceability | Matrix points to missing folder, says `file_exists: true` | TC-002173 O31-01 |
| PIN missing on PIN debit | Interlink PIN block empty | Interlink D-01 |

### 14.2 Typical production issues – troubleshooting runbook [INDUSTRY]

| Symptom | Likely cause | First checks |
|---|---|---|
| Customer charged twice | Time-out → retried sale without TOR | Was a TOR sent? Same sequence no.? TOR queue order |
| Reversal rejected | Wrong Approval Number / amount / sequence | Compare reversal fields with original response |
| Many `S` / timed-out declines (`4I`, `6C`) | Host/network latency, line down | Comm test results; >3 consecutive time-outs marks line down |
| All chip transactions declined | Expired CA public keys, bad cryptogram | CA key checksum (Seg 130), EMV key load responses `L`/`M`/`X` |
| Partial approvals not handled | Terminal sends indicator `0`, or doesn't prompt for balance | Element 121, split-tender flow |
| Fleet declines | Restricted product codes, missing odometer/vehicle prompts | Segment 101/102, decline codes `3A`, `I3`, `W3` |
| Settlement totals mismatch | Unsent TORs, offline SAF not forwarded, voids missed | TOR queue before `222222`, batch exception report |
| Invalid PIN loops | Key/KSN mismatch (DUKPT) | KSN, terminal key injection |

**General approach:** reproduce → find the original request and response by **Terminal ID + Sequence Number** → compare against the spec field by field → check the related steps (original/reversal/TOR) → escalate with evidence (masked).

---

# Part C – Hands-on examples with sample transactions

> All files are in [test_data/](../../test_data/). Open them in VS Code. **Tip:** select a value; the status bar shows "*n* selected", which is the character count.

## Example 1 – Mastercard EMV chip purchase (find the defect)

**File:** [TD-TC-000422.step1.purchase.json](../../test_data/TD-TC-000422.step1.purchase.json)

### Step A – Decode it

| Field | Value | Meaning |
|---|---|---|
| MessageFormatVersionIdentifier | `ATL105` | Correct format ✅ |
| NumberofSegments | `03` | Segments 100, 111, 130 = 3 ✅ |
| PromptCode | `0` + `020` | POS Purchase, Credit card |
| AccountNumber | `5103887244023219` | `51…` → Mastercard range |
| CardDiscretionaryBlockData | `0630` | Expiry June 2030 |
| NonfuelAmount | `1500` | $15.00 (4 digits ≤ 7 ✅) |
| SequenceNumber | `000001` | 6 digits ✅ |
| ApprovalNumber | empty | Correct for a purchase ✅ |
| PartialApprovalIndicator | `1` | Partial approval supported |
| Table 005 | `051` | Chip contact, PIN capable |
| Table 031 | `00` | Terminal capability, look up in Appendix I (exercise: is `00` valid for a chip terminal?) |

### Step B – Count Segment 100 length
```
100 (3) + 081 (3) + 0 (1) + QKWM208613766679768592 (22) + 0020 (4)
+ 5103887244023219 (16) + 0630 (4) + 1500 (4) + 000001 (6) + 1 (1)
= 64 characters
+ 17 field separators (one per field, including empty ones)
= 81  → declared "081" ✅
```

### Step C – Check Segment 130 (chip)
| Field | Value | Check |
|---|---|---|
| EMVChipDataLength | `147` | 294 hex chars ÷ 2 = 147 bytes ✅ |
| Chip tag `9F02` (amount) | `000000001500` | = $15.00 = NonfuelAmount ✅ |
| Chip tag `5F2A` (currency) | `0840` | US dollar ✅ |
| Chip tag `84` (AID) | `A0000000042203` | Mastercard **US common debit** AID. ⚠️ Discuss: card type is `020` Credit |
| **EMVCardSequenceNumber** | **`25`** | ❌ Element 188 = **fixed 3 digits**, zero-padded. And chip tag `5F34` = `01`, so the expected value is **`001`** |

**Result: FAIL** (Element 188 width and value; Table 030 POS Condition Code missing, which is required for all EMV transactions per Appendix I-19), plus REVIEW questions (AID vs card type; Table 031 `00`). The [Learning Guide, Module 10](Core-Auth-Learning-Guide.md#module-10--emv-chip-data) decodes every chip tag in this file.

---

## Example 2 – Purchase reversal (two-step test)

**Files:** step 1 above + [TD-TC-000422.step2.reversal.json](../../test_data/TD-TC-000422.step2.reversal.json)

| Check | Step 1 | Step 2 | OK? |
|---|---|---|---|
| Prompt Code | `0020` | `8020` (reversal) | ✅ |
| Same card / terminal / sequence | ✅ | ✅ | ✅ |
| Segment 130 | present | absent | ✅ (not required on reversals) |
| NumberofSegments | `03` | `02` | ✅ |
| Amount / Approval No. | `1500` / empty | placeholders | ⚠️ BLOCKED until run time |
| Card data | `0630` | `0630` | ⚠️ REVIEW. §10.1.8.2 says follow-on transactions use expiry **YYMM** (`3006`) |

**Exercise – is `SegmentLength` = `091` possible?**
```
Step 1 data = 64. On the reversal add Approval Number (6) → 70
Amount if fully approved = 1500 (4 chars) → same as step 1 → 70
70 + 17 separators = 87  → expected "087"
"091" would need an 8-digit amount — impossible for Mastercard (max 7)
```
**Result:** ❌ Segment length `091` is wrong for any valid amount (the maximum is a 7-digit amount → `090`). This is the same defect pattern as TC-001871, Issue 3.

---

## Example 3 – Time-out reversal (TOR)

**Files:** [TD-TC-000423.step1.purchase.json](../../test_data/TD-TC-000423.step1.purchase.json), [TD-TC-000423.step2.timeout-reversal.json](../../test_data/TD-TC-000423.step2.timeout-reversal.json)

Story: the $15.00 purchase was sent and **no response arrived in 30 s**. The terminal queues a TOR.

| Check | Expected (§2.3) | In the step 2 data |
|---|---|---|
| Transaction Type | `Z` | `Z` ✅ |
| Same Terminal ID as original | Yes | `BGEN905847458928987770` |
| Same Sequence Number | Yes | `000001` |
| Approval Number | Empty (no response was received) | Empty ✅ |
| Amount | Original amount | `1500` ✅ |

**Questions to discuss:**
1. When exactly is this TOR transmitted? (Answer: before the next financial transaction from the same device, never before 30 s.)
2. What if the TOR also times out? (Retry, at most 3 times in total, one per 30 s.)
3. Look at `TD-TC-000430.step3.tor-retry.json` and `step4.tor-retry.json`. Which TOR rule do they test?

---

## Example 4 – Mastercard Fleet with product codes

**Read:** [TC-002173 walkthrough](../TC-002172-2176/TC-002173_Step-by-Step_Check_Walkthrough.md) (a full 10-step example)

| Concept | Value in TC-002173 |
|---|---|
| Prompt Code | `0080` → `8080` (purchase → reversal, MC Fleet) |
| Fleet data (Seg 101) | Odometer `0128345`, Vehicle `0042` |
| Product data (Seg 102) | Service level `F`, product code `400` General merchandise (Appendix F), `1500` |
| Defects | FL-02 Seg 102 length, FL-03 EMV seq no. width, FL-04 random EMV additional info, O31-01 traceability |

**Exercise:** if the customer had bought **unleaded regular fuel** instead, which Appendix F product code goes in Segment 102, and which amount field should be used? (Answer: `001` Unleaded, Fuel Purchase Amount.)

---

## Example 5 – Partial approval and split tender (on paper)

1. Purchase `1500` with Partial Approval Indicator `1`.
2. Response: Response Code `F`, Approved Amount `000001000` ($10.00).
3. Remaining balance = 1500 − 1000 = **`500`** → second card, **new** Sequence Number.
4. To void the first payment: reversal amount = **`1000`** (approved amount, leading zeros removed), same Sequence Number as step 1, Approval Number from step 1 response.

See [ATL105-TD-Validation-Findings-Explained](<../../sample/ATL105-TD-Validation-Findings-Explained 1.md>) Issues 2 and 3 for the real defects in this flow.

---

# Part D – FAQ

**Q1. I've never worked in payments. What's the minimum I need to know?**
Prompt Codes, Segment 100/111/130 fields, how to count segment lengths, and the purchase → reversal / TOR flows. Parts C and F cover all of this.

**Q2. Is ATL105 the same as ISO 8583?**
No. ATL105 is BUYPASS's terminal-to-host format (segments and separators). ISO 8583 is the network-side standard (MTI, bitmap, data elements). The host converts between them.

**Q3. Why do JSON files say `SegmentLength` but the JSON has no separators?**
The JSON is a readable representation. On the wire each field is followed by a Field Separator, and the length counts them. Count characters in the JSON, then add one per field.

**Q4. Which spec release should I use?**
**2026-4** for current validation work. Older reports and AI citations may use 2026-3 page numbers. Cite **section/element/appendix** numbers to avoid confusion.

**Q5. What's the difference between FAIL, BLOCKED and REVIEW?**
FAIL breaks a spec rule. BLOCKED contains placeholder text and can't be sent. REVIEW is acceptable but needs SME/client confirmation.

**Q6. Are placeholders like `<ApprovalNumber from step 1 response>` defects?**
Not by themselves. They are BLOCKED until run time. Lengths calculated *from* a fake value (e.g. an 8-digit amount) **are** defects.

**Q7. Why does a reversal usually not include the chip segment?**
ATL105 says EMV data is not required on reversals (§10.14.2.4). The chip data authenticates the card at the original purchase. A reversal matches the original by sequence number, approval number, card and amount.

**Q8. What is a TOR and why is it so important?**
A Time-out Reversal undoes a transaction whose response never arrived. Without it, the customer could be charged while the merchant thinks the sale failed.

**Q9. What does Response Code `1` mean?**
"Declined" for financial transactions. It means approved only for a communications test. Check Element 26 for the decline reason.

**Q10. What are product codes and PSPC, and where are they used?**
Segment 102 product codes are 3-digit codes from ATL105 Appendix F that say what was bought. PSPC is the similar Conexxus industry list. ATL105 uses it for the host-based purchase restriction returned on enhanced fleet EMV responses (Segment 112, Table 034). Both matter mostly for fuel/convenience and fleet card restrictions.

**Q11. Are the card numbers real?**
No. Test data uses synthetic PANs that pass the Luhn check. Still, never paste real customer data into reports.

**Q12. Can the automation framework approve test cases?**
No. It flags `AI_DEFECT`, `DISAGREE` and `ORACLE_GAP`. Only an authorised reviewer can approve expected outcomes.

**Q13. How do I run the framework?**
From `regression-artifact-validator/`: `.\framework.ps1 -List`, then `.\framework.ps1 -Task <name>`. Maven, Java, Python and Node must be installed.

**Q14. Where do I report findings?**
In a markdown report under `md files/<TC range>/`, using the 5-part defect format: **Where / Generated / Expected / Rule / Fix**. Follow the branch rules in the [root README](../../README.md): work on a child branch of `Develop` and merge via PR.

**Q15. What's the difference between Mastercard Preauthorization and Final Authorization?**
Pre-auth = estimated amount, may change, 30-day chargeback protection (BUYPASS auth/completion). Final = exact known amount, 7 days (BUYPASS sale/reversal/return).

---

# Part E – KT quiz and interview-style questions

## E.1 Quick quiz (multiple choice)

1. Prompt Code `8020` means:
   a) Purchase, debit  b) Reversal, credit  c) Return, credit  d) TOR, credit
2. How long does a terminal wait before declaring a time-out?
   a) 10 s  b) 15 s  c) 30 s  d) 60 s
3. Response Code `F` means:
   a) Fraud  b) Failed  c) Partial approval  d) Fleet
4. Maximum Mastercard amount length in Nonfuel Amount:
   a) 6  b) 7  c) 8  d) 9
5. Which segment carries EMV chip data?
   a) 100  b) 102  c) 111  d) 130
6. A TOR may be attempted at most:
   a) 1 time  b) 3 times  c) 5 times  d) unlimited
7. How do you remove a hold from an auth-only transaction?
   a) TOR  b) Reversal `8`  c) Cancellation `S`  d) Return `7`
8. Product code `955` is:
   a) Car wash  b) Diesel  c) Cash back  d) Tax
9. Table 005 value `051` means:
   a) Keyed, PIN capable  b) Chip contact, PIN capable  c) Contactless, no PIN  d) Swipe
10. EMV Card Sequence Number `1` should be sent as:
    a) `1`  b) `01`  c) `001`  d) `0001`

## E.2 Short-answer questions
11. Why must a reversal carry the same Sequence Number as the original?
12. A partial approval gave `000000800` on a $15.00 sale. What amount goes in the reversal, and in the split-tender request?
13. Name three fields that link step 1 and step 2 of a purchase → reversal test.
14. Why is Table 005 `018` together with Table 031 `12` a defect?
15. How is Segment Length calculated?

## E.3 Interview-style questions
16. Walk me through an authorization from card tap to receipt.
17. What is the difference between authorization, clearing and settlement?
18. Explain dual-message vs single-message processing, with an example network.
19. What is STIP and when does it happen? What are the risks for the issuer?
20. Name five ISO 8583 data elements and their purpose. What is the MTI for a reversal?
21. How would you design negative tests for a time-out reversal flow?
22. What does an EMV ARQC prove, and where is it in the message?
23. A merchant complains customers are charged twice. How do you investigate?
24. How would you validate thousands of AI-generated test data files efficiently?
25. What is the difference between a defect and a review item in our process? Why keep them separate?

## E.4 Answer key

| # | Answer |
|---|---|
| 1 | b |
| 2 | c |
| 3 | c |
| 4 | b |
| 5 | d |
| 6 | b |
| 7 | c |
| 8 | c |
| 9 | b |
| 10 | c |
| 11 | The host uses it (with terminal, card, approval number) to find and undo the original transaction |
| 12 | Reversal: `800`. Split tender: remaining `700`, with a new Sequence Number |
| 13 | Any three of: Account Number, Terminal ID, Sequence Number, Approval Number, amount |
| 14 | `018` says "no chip capability"; `12` says "hybrid chip reader". One terminal can't be both, and capability doesn't change with entry mode |
| 15 | Count every character in the segment (including type and length fields) plus one Field Separator per field, including empty fields (with segment-specific rules, e.g. Seg 102 `\` delimiters) |
| 16 | Card read → ATL105 request + 30 s timer → host validates/routes → network → issuer decides → response (code, approval no.) → receipt → later completion/settlement |
| 17 | Authorization = permission/hold (real time). Clearing = exchange of final transaction details (batch). Settlement = actual funds movement |
| 18 | Dual: auth now, clearing later (Mastercard/Visa credit). Single: auth and financial posting in one message (PIN debit, e.g. Interlink) |
| 19 | Stand-In Processing: the network approves/declines on the issuer's behalf when the issuer is unavailable, using issuer limits. Risk: approvals without real-time balance/fraud checks |
| 20 | E.g. DE2 PAN, DE3 processing code, DE4 amount, DE11 STAN, DE39 response code. Reversal MTI 0400 (advice 0420) |
| 21 | TOR before 30 s, from a different device, 4th attempt, two TORs within 30 s, TOR for auth-only (should be cancellation), TOR for debit completion, next-day TOR, TOR response = decline (still completes) |
| 22 | That the card is genuine and the transaction data wasn't altered. Tag `9F26` inside Segment 130 EMV Chip Data (DE55 on the network side) |
| 23 | Find both transactions by Terminal ID + Sequence Number. Check for a time-out and whether a TOR was sent/queued. Check the retry logic and duplicate sequence numbers. Check settlement |
| 24 | Rule catalogs from the spec, automated structural checks (lengths, widths, code values, cross-field consistency), sampling for manual review, traceability checks, independent oracles for expected outcomes |
| 25 | A defect breaks a spec rule and must be fixed. A review item is acceptable but needs confirmation. Mixing them hides real defects or blocks valid data |

---

# Part F – Glossary and one-page cheat sheet

## F.1 Glossary

| Term | Meaning |
|---|---|
| Acquirer | Merchant's bank / processor side |
| AID | Application Identifier on a chip card (identifies brand/product) |
| ARQC | Authorization Request Cryptogram from the chip card (tag 9F26) |
| ATL105 | BUYPASS terminal-to-host message format |
| AVS | Address Verification Service |
| BR / TS / TC / TD | Business Requirement / Test Scenario / Test Case / Test Data |
| BUYPASS | Fiserv's payment host platform |
| CVM | Cardholder Verification Method (PIN, signature, none) |
| DUKPT | Derived Unique Key Per Transaction – PIN encryption scheme |
| EMV | Chip card standard (Europay, Mastercard, Visa) |
| Field Separator | Character after each field in an ATL105 segment; counted in Segment Length |
| Issuer | Cardholder's bank |
| Luhn | Check-digit algorithm for card numbers |
| MTI | ISO 8583 Message Type Indicator |
| PAN | Primary Account Number (card number) |
| Partial approval | Approval for less than the requested amount (Response `F`) |
| Prompt Code | Transaction Type + Card Type (Element 78) |
| PSPC | Payment System Product Codes (Conexxus). ATL105 uses them for host-based purchase restrictions; Segment 102 uses ATL105 Appendix F |
| SAF | Store and Forward (offline approvals sent later) |
| Sequence Number | 6-digit number that matches a request with its response / reversal |
| Settlement | Movement of funds after clearing |
| STIP | Stand-In Processing by the network |
| TOR | Time-out Reversal (Transaction Type `Z`) |
| TransArmor | Fiserv tokenization/encryption service |

## F.2 Cheat sheet

```
PROMPT CODE  = TxnType(1) + CardType(3)
  TxnType: 0 Purchase | 3 AuthOnly | 7 Return | 8 Reversal | S Cancel | Z TOR | 9 Special
  CardType: 011 Debit | 020 Credit | 080 MC Fleet

SEGMENTS: 100 Standard | 101 Fleet | 102 Product (App F) | 111 Variable Info | 130 EMV
SEGMENT LENGTH = all characters + 1 separator per field (empty fields too)

RESPONSE (E83): 0 approved purchase | 2 approved auth-only | F partial | 1 declined | S retry
APPROVAL NO. (E5): 6 chars – empty on purchase, required on reversal
APPROVED AMT (E6): 9 digits zero-filled – strip zeros before reuse
SEQUENCE NO. (E86): 6 digits – same on reversal/TOR, new on split tender

TABLE 005 (entry mode): 01 keyed | 05 chip | 07 contactless chip | 90/02 swipe
                        91 contactless MSR | 79/80 fallback | 10 COF | 82 mobile
                        + PIN digit: 1 capable | 8 contactless-MSR-only terminal
TABLE 031 (capability): 12 hybrid chip | 07 contactless MSR only

MASTERCARD: PAN 51–55 / 2221–2720 | amount max 7 digits | authorizer 03
TOR: wait 30 s | same device | before next txn | max 3 | 1 per 30 s | same day
EMV: Seg130 not required on reversals | E188 = 3 digits | 9F02 = amount | 9F26 = cryptogram
PRODUCT CODES (App F): 001 unleaded | 019 diesel | 102 car wash | 400 merchandise | 955 cash back
VERDICTS: FAIL | BLOCKED | REVIEW | PASS   (tool: AI_DEFECT | DISAGREE | AGREE | ORACLE_GAP)
```

---

*Prepared for Core Auth KT. Sources: ATL105 spec (repo extract, release 2026-3; validation against 2026-4), Conexxus PSPC v3.7, repository artifacts. Sections marked [INDUSTRY] should be confirmed with a payments SME before being used as test oracles.*
