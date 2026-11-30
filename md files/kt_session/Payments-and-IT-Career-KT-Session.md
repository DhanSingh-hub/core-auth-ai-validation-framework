# Payments Domain + IT Basics – KT Session for New Joiners

**Audience:** Someone new to the payments domain (fresher, career switcher, or a tester moving from another domain)
**Level:** Beginner → Intermediate
**Language:** Simple English, with examples
**Duration:** 3 sessions of about 90 minutes each, plus 2 weeks of self-study
**Project used as the example:** this repository, the *Core Auth AI Validation Framework*

> **How this guide fits with the other KT documents**
>
> | Document | Purpose |
> |---|---|
> | **This guide** | The big picture: how payments work, the IT skills you need, how this framework fits, and how to grow your career |
> | [Core-Auth-KT-Session.md](Core-Auth-KT-Session.md) | A 60-minute technical KT on Core Auth, ATL105, response codes, reversals and the test strategy |
> | [Core-Auth-Learning-Guide.md](Core-Auth-Learning-Guide.md) | Detailed self-study: field-by-field ATL105 decoding, segment length counting, EMV, practice lab |
>
> Read this guide first. Then move to the other two.

### Where the facts come from

| Label | Meaning |
|---|---|
| **[REPO]** | Seen in this repository (files, framework, reports) |
| **[ATL105]** | From the BUYPASS ATL105 Message Format Specification used by this project |
| **[INDUSTRY]** | General payments or IT knowledge. Project rules can differ, so check project details with an SME (subject matter expert). |

---

## Contents

- [Session plan](#session-plan)
- [Part 1 – The payments domain in simple words](#part-1--the-payments-domain-in-simple-words)
- [Part 2 – Payment terms you will hear every day](#part-2--payment-terms-you-will-hear-every-day)
- [Part 3 – How payment messages look](#part-3--how-payment-messages-look)
- [Part 4 – IT knowledge every payments engineer needs](#part-4--it-knowledge-every-payments-engineer-needs)
- [Part 5 – Testing and quality engineering in payments](#part-5--testing-and-quality-engineering-in-payments)
- [Part 6 – AI in payments testing (and why we validate AI)](#part-6--ai-in-payments-testing-and-why-we-validate-ai)
- [Part 7 – Tour of this framework](#part-7--tour-of-this-framework)
- [Part 8 – Your first two weeks: hands-on plan](#part-8--your-first-two-weeks-hands-on-plan)
- [Part 9 – Career guide for the payments domain](#part-9--career-guide-for-the-payments-domain)
- [Part 10 – Security, compliance and good habits](#part-10--security-compliance-and-good-habits)
- [Part 11 – Quiz with answers](#part-11--quiz-with-answers)
- [Part 12 – Glossary](#part-12--glossary)

---

## Session plan

| Session | Topics | Parts | Outcome |
|---|---|---|---|
| **Day 1 – Payments** (90 min) | How a card payment works, players, money flow, card types, message basics | 1, 2, 3 | You can explain a card payment to a friend |
| **Day 2 – IT and testing** (90 min) | Git, JSON, APIs, Java/Maven, PowerShell, testing types, AI validation | 4, 5, 6 | You can run the framework and read a test data file |
| **Day 3 – Framework and career** (90 min) | Repository tour, workflow, hands-on, career path, security | 7, 8, 9, 10 | You know what to do in your first two weeks and for the next 2–3 years |

**Tip for the presenter:** In each session, stop every 20 minutes and ask one quiz question from [Part 11](#part-11--quiz-with-answers).

---

# Part 1 – The payments domain in simple words

## 1.1 What is a "payment"?

A payment moves money from one person to another. When you tap a card at a fuel station, many systems talk to each other within **1 to 3 seconds** to decide one thing:

> **"Can this customer pay this amount, yes or no?"**

That decision is called **authorization**. This project, *Core Auth*, is about authorization ("Auth").

## 1.2 A story: buying fuel with a card

Riya fills ₹2,000 (or $25) of fuel and taps her Mastercard credit card.

```text
 Riya's card ──► Fuel pump / POS terminal ──► Merchant host (e.g. Fiserv BUYPASS)
                                                     │
                                                     ▼
                                              Card network (Mastercard)
                                                     │
                                                     ▼
                                              Riya's bank (Issuer)
                                                     │
                     "Approved, approval number 123456"
 Riya's card ◄── Fuel pump ◄── Merchant host ◄── Network ◄─┘
```

1. **The card is read.** It can be inserted (chip), tapped (contactless) or swiped (magnetic stripe).
2. **The terminal builds a request message** with the card number, amount, how the card was read, and so on.
3. **The merchant host / processor** (for example Fiserv) checks the request and routes it.
4. **The card network** (Mastercard, Visa, etc.) sends it to the right bank.
5. **The issuer** (Riya's bank) checks the balance or credit limit, fraud rules and card status, then says yes or no.
6. **The response travels back.** The pump prints "APPROVED".
7. **Later that night**, the money actually moves. This is called **clearing and settlement**.

> **Key idea:** Authorization only *reserves* the money. Settlement actually *moves* it. [INDUSTRY]

## 1.3 The five main players

| Player | Simple meaning | Example |
|---|---|---|
| **Cardholder** | The person who pays | Riya |
| **Merchant** | The shop that sells | Fuel station |
| **Acquirer / Processor** | The company that serves the merchant and connects it to networks | Fiserv |
| **Card network (scheme)** | The "road" between acquirers and issuers. It also sets the rules. | Mastercard, Visa, Discover, Amex |
| **Issuer** | The bank that gave the card to the cardholder | Riya's bank |

**Memory trick:** *"Card → Shop → Fiserv → Network → Bank"*

## 1.4 Where Fiserv fits

Fiserv is one of the world's largest payment technology companies. It works on both sides:

- **Merchant side (acquiring):** terminals, gateways and host systems such as **BUYPASS**, which receives messages in the **ATL105** format. This project tests that side.
- **Bank side (issuing and core banking):** card management and account systems.

So when you work here, you learn how payments work end to end. That knowledge is valuable for your whole career.

## 1.5 Types of cards

| Card | Whose money? | Usually needs | Example in this repo |
|---|---|---|---|
| **Credit** | The bank's money, which the cardholder pays back later | Signature or nothing; PIN in some countries | `md files/Mastercard Credit/` |
| **Debit** | Money in the cardholder's own account | Often a PIN | `Interlink Debit/` (Visa's PIN debit network) |
| **Prepaid / gift** | Money loaded in advance | – | – |
| **Fleet** | Company cards for vehicles; extra data such as odometer and driver ID | Prompts at the pump | See the Fleet examples in the other KT docs |
| **EBT** | Government benefits | PIN | – |

## 1.6 How the card is read (entry mode)

| Method | How | Security |
|---|---|---|
| **Magnetic stripe (swipe)** | Old stripe on the back | Low, because it is easy to copy |
| **EMV chip (insert)** | The chip creates a one-time code (cryptogram) for each transaction | High |
| **Contactless (tap)** | Chip over radio (NFC), also phones and watches | High |
| **Manual / keyed** | The card number is typed in | Low |
| **E-commerce (card not present)** | Online payment | Needs extra checks, such as 3-D Secure |

Why testers care: the **entry mode** field must match the data in the message. For example, if the message says "chip inserted", chip data must be present. Mismatches like this are common defects. [REPO – see the Learning Guide, Module 2.5]

## 1.7 The life of a transaction

| Step | What happens | Simple example |
|---|---|---|
| **Authorization** | Ask the issuer for approval | "Can Riya pay $25?" |
| **Pre-authorization + completion** | Reserve an estimated amount, then send the final amount | Pay at the pump: reserve $100, final fuel $25 |
| **Reversal / void** | Cancel an approved authorization | The customer changes their mind |
| **Time-out reversal (TOR)** | The terminal never got a reply, so it cancels "just in case" | Network delay; avoids charging twice |
| **Refund / return** | Give money back after the sale | The product is returned |
| **Clearing** | Send the final transaction details to the issuer | End of day batch |
| **Settlement** | Money actually moves between banks | Next day |
| **Chargeback / dispute** | The cardholder disputes the charge | "I never bought this" |

## 1.8 Where the money goes (fees, simply) [INDUSTRY]

For a $100 card sale, the merchant may receive about $97–$98. The rest is split:

- **Interchange fee** → to the issuer (the largest part)
- **Scheme fee** → to the network
- **Acquirer markup** → to the processor (for example Fiserv)

The total is called the **MDR (Merchant Discount Rate)**.

## 1.9 Other payment rails (good for career awareness)

| Rail | Region | What it is |
|---|---|---|
| **UPI** | India | Real-time bank-to-bank payments from a phone |
| **IMPS / NEFT / RTGS** | India | Bank transfers (instant / batch / high-value) |
| **ACH** | USA | Batch bank transfers (salary, bills) |
| **FedNow / RTP** | USA | Real-time payments |
| **SEPA / SEPA Instant** | Europe | Euro bank transfers |
| **SWIFT** | Global | Cross-border bank messaging |
| **Wallets** | Global | Apple Pay, Google Pay, Paytm, PayPal |

Cards, UPI and real-time payments all use the same core ideas: **request → validate → authorize → respond → settle**. Once you learn one well, the others are easier.

---

# Part 2 – Payment terms you will hear every day

| Term | Simple meaning |
|---|---|
| **PAN** | Primary Account Number, the 13–19 digit card number. The first digit hints at the network: `4` Visa, `5` or `2` Mastercard, `3` Amex, `6` Discover. |
| **BIN / IIN** | The first 6–8 digits of the PAN. They identify the issuing bank. |
| **Luhn check** | A simple math check on the PAN that catches typing mistakes |
| **Expiry date** | `YYMM` in messages (not `MMYY`, a common defect) |
| **CVV / CVC** | The 3-digit security code. It must **never** be stored. |
| **PIN / PIN block** | The secret number. It always travels **encrypted** as a "PIN block". |
| **Track 2** | Data on the magnetic stripe: PAN, expiry and service code |
| **EMV** | The chip card standard (Europay, Mastercard, Visa) |
| **Cryptogram (ARQC)** | A one-time code made by the chip that proves the card is real |
| **Tokenization** | Replacing the PAN with a substitute value (a token) |
| **Approval code** | A 6-character code the issuer returns when it approves |
| **Response code** | Tells you whether the transaction was approved or declined, and why |
| **Partial approval** | The issuer approves only part of the amount (for example $40 of $50). The customer pays the rest another way (split tender). |
| **Stand-in (STIP)** | The network or host approves for the issuer when the issuer is down |
| **Store and forward** | The terminal approves offline and sends the transaction later |
| **Batch / totals** | The day's transactions summed up for reconciliation |
| **MCC** | Merchant Category Code, such as 5541 for service stations [INDUSTRY] |
| **Product code** | Says *what* was bought (unleaded fuel, diesel, car wash). This repo uses ATL105 Appendix F and Conexxus PSPC. [REPO] |
| **ISO 8583** | The global standard format for card messages [INDUSTRY] |
| **ATL105** | Fiserv BUYPASS's message format that this project validates [REPO] |
| **PCI DSS** | The security standard for anyone who handles card data |

---

# Part 3 – How payment messages look

## 3.1 Why messages matter

Systems talk using **messages**, which are fixed-format strings of fields. If one field is wrong (wrong length, wrong code, missing value), the transaction may be **declined or wrongly charged**. Testers in payments spend much of their time checking these fields.

## 3.2 ISO 8583 in one minute [INDUSTRY]

```text
MTI   | Bitmap            | Field 2 (PAN) | Field 3 (Processing code) | Field 4 (Amount) | ...
0100  | 7234054128C28805  | 5103887244023219 | 000000                 | 000000002500     | ...
```

- **MTI (Message Type Indicator):** `0100` authorization request, `0110` authorization response, `0400` reversal, and so on.
- **Bitmap:** says which fields are present.
- **Data elements:** numbered fields such as 2 = PAN, 4 = amount, 39 = response code.

## 3.3 ATL105 – the format in this project [ATL105][REPO]

ATL105 groups fields into **segments**. Each segment has a type number and a length.

| Segment | Name | Holds |
|---|---|---|
| **100** | Standard Message Data | Terminal, transaction type, card, amounts, sequence number |
| **101** | Fleet data | Driver, vehicle, odometer |
| **102** | Product data | What was bought (product codes, quantity, price) |
| **111** | Variable Information Data | Small tagged values, such as entry mode (table 005) and terminal capability (table 031) |
| **130** | EMV request data | Chip data in TLV (tag–length–value) format |

### Real example from this repo: a purchase reversal

File: [TD-TC-000422.step2.reversal.json](../../test_data/TD-TC-000422.step2.reversal.json) [REPO]

```json
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "091",
  "PromptCode": { "TransactionType": "8", "CardType": "020" },
  "AccountNumber": "5103887244023219",
  "NonfuelAmount": "<NonfuelAmount from step 1 response>",
  "SequenceNumber": "000001",
  "ApprovalNumber": "<ApprovalNumber from step 1 response>",
  "PartialApprovalIndicator": "1"
},
"Variable Information Data Segment": {
  "SegmentType": "111",
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformation": "051" },
    { "VariableInformationIndicator": "031", "VariableInformation": "00" }
  ]
}
```

How to read it in plain words:

| Field | Value | Meaning |
|---|---|---|
| `TransactionType` | `8` | **Purchase reversal**, which undoes an earlier purchase |
| `AccountNumber` | starts with `5` | A Mastercard PAN (test card) |
| `ApprovalNumber` | `<... from step 1 response>` | A **placeholder**. The reversal must carry the approval number from the original purchase. This is how two steps are **linked**. |
| `PartialApprovalIndicator` | `1` | The terminal supports partial approval |
| Table `005` = `051` | | Chip inserted; terminal can take a PIN |
| Table `031` = `00` | | Terminal capability "unspecified". The Learning Guide flags this as **REVIEW**: the chip data suggests a chip-capable terminal. |

**Lesson:** A good payments tester does not only check "is the JSON valid?" They ask **"Does this data make business sense together?"**

> Want to go deeper? Counting `SegmentLength`, decoding chip data and all codes are in [Core-Auth-Learning-Guide.md](Core-Auth-Learning-Guide.md), Modules 3, 4 and 10.

---

# Part 4 – IT knowledge every payments engineer needs

You do not need to master everything on day 1. Use this as a checklist. ✅ = needed in your first month for this project.

## 4.1 Computer and operating system basics

| Topic | What to know | In this project |
|---|---|---|
| Files, folders, paths | Absolute vs relative paths; Windows uses `\` | Paths in the repo have spaces, such as `md files`, so wrap them in quotes |
| Command line ✅ | Move around (`cd`), list (`Get-ChildItem`), run scripts | We use **PowerShell** on Windows |
| Environment variables | `PATH`, `JAVA_HOME` | Needed for Java, Maven and Python |
| Encoding | UTF-8, line endings (CRLF/LF) | Important when comparing files |

## 4.2 Git and GitHub ✅

Git keeps the history of every change. GitHub hosts the repository and pull requests (PRs).

| Command | What it does |
|---|---|
| `git clone <url>` | Copy the repository to your machine |
| `git checkout Develop` then `git checkout -b feature/<your-name>-<topic>` | Create **your own branch** from `Develop` |
| `git status` | See what changed |
| `git add .` then `git commit -m "message"` | Save a snapshot |
| `git pull --rebase` | Get the latest changes from others |
| `git push` | Send your commits to GitHub |

**This repository's rules** (from the [root README](../../README.md)) [REPO]:

1. Work on a child branch of `Develop`, never on `Develop` directly.
2. Commit and push **at least every 30 minutes**.
3. Merge into `Develop` only through a **pull request**.
4. **Never push to `main`.** A `pre-push` hook blocks it. `main` is updated weekly from `Develop`.
5. If your branch conflicts with `Develop`, contact Mr Dhan Singh **before** resolving it.

The VS Code task **Git sync reminder** ([git-sync-reminder.ps1](../../scripts/git-sync-reminder.ps1)) reminds you about uncommitted or unpushed work. Allow automatic tasks when VS Code asks.

## 4.3 Data formats ✅

| Format | Looks like | Used for |
|---|---|---|
| **JSON** | `{ "key": "value" }` | Test data in [test_data/](../../test_data), metadata, reports |
| **JSON Schema** | Rules that describe valid JSON | [contract/](../../regression-artifact-validator/contract) and ATL105 schemas |
| **CSV / Excel** | Tables | Requirement matrices, such as `Mastercard_Credit_Purchase_FR_Matrix (1) 1.xlsx` |
| **Markdown (.md)** | Simple formatted text | All reports and this guide |
| **XML** | `<tag>value</tag>` | Maven `pom.xml`; ISO 20022 bank messages |
| **Hex / binary** | `9F26 08 A1B2...` | EMV chip data (TLV) |

**Practice:** open any file in [test_data/](../../test_data) and name each segment and field.

## 4.4 Programming

| Language | Why it matters | In this project |
|---|---|---|
| **Java** ✅ | The most common language in banks and payment processors | Validation engine in `regression-artifact-validator/src/main/java/com/coreauth/validator/` |
| **Python** | Scripts, data analysis, AI | Training and assessment scripts in [scripts/](../../regression-artifact-validator/scripts) |
| **JavaScript / Node.js** | Tools, UI, Excel export | `export-atl105-validation-workbook.cjs` |
| **PowerShell** | Windows automation | [framework.ps1](../../regression-artifact-validator/framework.ps1) |
| **SQL** | Querying transaction databases | Essential in most payments jobs |
| **COBOL / mainframe** (optional) | Many core banking and card systems still run on mainframes | Good to know about |

Java topics to learn first: classes and objects, collections (`List`, `Map`), exceptions, file reading, JSON with **Jackson**, unit tests with **JUnit 5** and **AssertJ**.

## 4.5 Build tools ✅

**Maven** builds Java projects. [pom.xml](../../regression-artifact-validator/pom.xml) lists the dependencies: Jackson (JSON), json-schema-validator, OpenCSV, JUnit 5, AssertJ and Cucumber. [REPO]

| Command (run inside `regression-artifact-validator`) | Meaning |
|---|---|
| `mvn compile` | Compile the code |
| `mvn test` | Run all tests |
| `mvn '-Dtest=RepositoryStructureTest' test` | Run one test class |

## 4.6 APIs and networking

| Topic | Simple meaning |
|---|---|
| **API** | A way for one program to ask another for something |
| **REST** | APIs over HTTP using `GET`, `POST`, etc. with JSON bodies. Modern payment gateways use them. |
| **HTTP status codes** | `200` OK, `400` bad request, `401` unauthorized, `500` server error |
| **TCP/IP, sockets** | Card host messages (ISO 8583 / ATL105) often travel over raw TCP connections |
| **TLS** | Encryption in transit. Required for card data. |
| **Timeouts and retries** | Very important in payments, because a lost reply can cause double charges. This is why **time-out reversals** exist. |
| **Idempotency** | Sending the same request twice must not charge twice |

Tools to learn: **Postman** (API testing) and **curl**.

## 4.7 Databases

- **SQL basics:** `SELECT`, `WHERE`, `JOIN`, `GROUP BY`. You will use these to look up transactions by date, terminal or approval number.
- **Transactions (ACID):** a database guarantee that money updates either fully happen or do not happen at all.
- Common in payments: Oracle, DB2, SQL Server, PostgreSQL.

## 4.8 Software delivery

| Topic | Simple meaning |
|---|---|
| **SDLC** | Requirements → design → build → test → release → support |
| **Agile / Scrum** | Work in 2-week sprints, with stand-ups, backlog, sprint review and retrospective |
| **Jira / Azure DevOps** | Track stories, tasks and defects |
| **CI/CD** | Automatic build and test on every change (GitHub Actions, Jenkins) |
| **Confluence** | Team documentation. The framework even has a `confluence` package. [REPO] |
| **Cloud** | Azure / AWS basics are a growing need in payments |
| **Containers** | Docker and Kubernetes package and run applications |

## 4.9 Editor: VS Code ✅

- Open the repository folder, not a single file.
- Useful extensions: Java Extension Pack, Python, Markdown Preview, GitLens, and GitHub Copilot.
- Use **Ctrl+Shift+F** to search across the repository, for example for a test case ID such as `TC-000422`.

---

# Part 5 – Testing and quality engineering in payments

## 5.1 Why testing is extra important in payments

A bug can mean customers are **charged twice**, merchants **lose money**, or the company **fails an audit**. That is why payments companies invest heavily in QE (quality engineering), and why QE skills in payments are in high demand.

## 5.2 Types of testing

| Type | Question it answers | Payments example |
|---|---|---|
| **Unit** | Does this small piece of code work? | Does the Luhn check work? |
| **Integration** | Do two systems talk correctly? | Terminal ↔ host message exchange |
| **Functional / system** | Does the feature meet the requirement? | Mastercard credit purchase is approved |
| **Regression** | Did a new change break old features? | **This project's main focus** |
| **End-to-end (E2E)** | Does the whole journey work? | Card tap → approval → settlement |
| **Negative** | Does the system reject bad input safely? | Expired card, wrong PIN, bad segment length |
| **Performance / load** | Can it handle peak traffic? | Black Friday volumes |
| **Security** | Is card data protected? | PIN never in clear text |
| **Certification** | Does the network accept us? | Mastercard / Visa certification test scripts |
| **UAT** | Does the business accept it? | Sign-off by product owners |

## 5.3 The testing artifact chain (very important) [REPO]

This framework is built around one chain. Learn it well:

```text
BR  ──►  TS  ──►  TC  ──►  TD
Business   Test       Test     Test
Requirement Scenario  Case     Data
```

| Artifact | Plain meaning | Example |
|---|---|---|
| **BR** – Business Requirement | *What* the system must do | "A Mastercard credit purchase must carry the chip data when the card is inserted." |
| **TS** – Test Scenario | A situation to test | "Chip-inserted Mastercard credit purchase, then reversal" |
| **TC** – Test Case | Steps and expected result | "Step 1: send purchase, expect approval. Step 2: send reversal with the step-1 approval number, expect approval." |
| **TD** – Test Data | The actual message or values | `TD-TC-000422.step1.purchase.json` and `TD-TC-000422.step2.reversal.json` |

**Traceability** means every TD links back to a TC, every TC to a TS, and every TS to a BR. If a link is missing, we cannot prove the requirement was tested.

## 5.4 BDD with Cucumber

**Behavior-Driven Development** writes tests in plain English (Gherkin):

```gherkin
Feature: Mastercard purchase reversal
  Scenario: Reversal uses the original approval number
    Given an approved Mastercard credit purchase
    When the terminal sends a purchase reversal
    Then the reversal must carry the approval number from the purchase
```

This repository has feature files such as `ai-output-vs-test-segment-wise.feature` and `coverage-mapping-ratio.feature` under `regression-artifact-validator/src/test/resources`. A sample run log is in [cucumber_feature_run.txt](../../cucumber_feature_run.txt). [REPO]

## 5.5 How to write a good defect

| Part | Good example |
|---|---|
| **Title** | `TC-000422 step 2: Segment 111 table 031 = 00 conflicts with chip entry mode 051` |
| **Where** | File, segment, field |
| **Expected** | `05` or `12` (chip-capable terminal), per the ATL105 Segment 111 table 031 |
| **Actual** | `00` |
| **Evidence** | Spec section, file path, screenshot or log |
| **Impact** | The host may treat the terminal as not chip-capable, which can affect liability or decline logic |
| **Severity** | High / Medium / Low |

**Golden rule:** Always cite the **source** (spec section or requirement ID). "I think" is not evidence.

---

# Part 6 – AI in payments testing (and why we validate AI)

## 6.1 What problem does this project solve?

An **AI solution** generates payments testing artifacts automatically: business requirements, scenarios, test cases and test data. It produces **thousands** of them quickly. For example, one run (Run4) produced **21,531** test cases. [REPO]

But AI can be **wrong with confidence**. It may:

- use the wrong code (for example an expiry date as `MMYY` instead of `YYMM`),
- miscount segment lengths,
- invent rules that are not in the specification,
- forget to link a reversal to its original purchase.

So the **Core Auth AI Validation Framework** checks AI output **independently**, against the real specification (ATL105) and approved business requirements.

## 6.2 The verdict words used by the framework [REPO]

| Verdict | Simple meaning |
|---|---|
| `AI_DEFECT` | The framework found a structural or declaration error in the AI's output |
| `DISAGREE` | The AI's expected outcome does not match the approved outcome |
| `AGREE` | A full, independent match with an approved outcome (never assumed) |
| `ORACLE_GAP` | There is no approved "right answer" yet to compare with. A human reviewer must decide. |
| `REVIEW_REQUIRED` | A human SME must look at it |

**Oracle** = the trusted source of the correct expected result.

## 6.3 Important principles (learn these, they apply everywhere)

1. **Independence:** Never copy the AI's answer into the "expected result". The reviewer must use the spec, not the AI output.
2. **Evidence over opinion:** Every decision needs a source, such as a spec section, file hash or approved review record.
3. **Humans approve:** Tools find candidates. Only an authorized reviewer approves outcomes. Agents must not invent approvals.
4. **Immutability:** Original AI inputs are never edited. New results go into **new** versioned files.
5. **Traceability by hash:** Files are fingerprinted with **SHA-256** so nobody can silently change them.

These ideas (AI governance, explainability, audit trails) are some of the most valuable skills in today's job market.

---

# Part 7 – Tour of this framework

## 7.1 Repository map (top level) [REPO]

| Folder / file | What is inside |
|---|---|
| [README.md](../../README.md) | Git branch rules |
| [regression-artifact-validator/](../../regression-artifact-validator) | **The main framework**: Java engine, scripts, specification pack |
| [test_data/](../../test_data) | Sample ATL105 test data JSON (purchase, reversal, TOR, split tender, totals) |
| `md files/` | Human-readable reports by area: `Mastercard Credit`, `TC-…` folders, `kt_session` (these guides) |
| `Interlink Debit/` | Manual validation reports for debit |
| `sample/` | Example validation summaries and findings for ATL105 test data |
| `shared-artifacts/` | Evidence packs from dated validation reviews |
| `PaymentSystemProductCodes_3.pdf` | Conexxus product code standard |
| `Mastercard_Credit_Purchase_FR_Matrix (1) 1.xlsx` | Functional requirement matrix for Mastercard credit purchase |
| [scripts/](../../scripts) | Git sync reminder |

## 7.2 Inside `regression-artifact-validator` [REPO]

| Path | Purpose |
|---|---|
| [framework.ps1](../../regression-artifact-validator/framework.ps1) | **Start here.** A safe launcher for named tasks |
| [framework-tasks.json](../../regression-artifact-validator/framework-tasks.json) | The list of tasks (build, test, structure, training, reviews) |
| [pom.xml](../../regression-artifact-validator/pom.xml) | Maven build file (Java) |
| [contract/](../../regression-artifact-validator/contract) | Producer-neutral vocabulary and schemas, so any AI or team can be validated the same way |
| `src/main/java/com/coreauth/validator/` | The Java engine (packages below) |
| `src/test/java/` | Unit and governance tests |
| [scripts/](../../regression-artifact-validator/scripts) | Python/Node pipelines ([scripts README](../../regression-artifact-validator/scripts/README.md)) |
| [specifications/ATL105/](../../regression-artifact-validator/specifications/ATL105) | The ATL105 spec pack: rules, schemas, AI inputs, outputs and reports |

### Java packages, in simple words

| Package | Simple role |
|---|---|
| `canonical` | Joins everything into one standard result per test case (for example `AiUnifiedValidationRunner`) and manages the outcome-oracle register |
| `rules` | Validation rules derived from the spec |
| `validation` | The checks themselves |
| `source` | Reads and cites the source specification |
| `coverage` | Measures how many requirements and rules are covered, and generates training reports |
| `traceable` | BR → TS → TC → TD links |
| `register` | Versioned registers of reviews and decisions |
| `paths` | Safe, central handling of file paths |
| `confluence` | Publishing or reading documentation |

### The ATL105 specification pack

| Folder | Purpose |
|---|---|
| `docs/specs/kb/` | Rule catalogs per segment (601 rules across 49 segments at the last snapshot) |
| `docs/test-validation-strategy/` | Strategy, review policy, RAID log, presentations ([validation strategy](../../regression-artifact-validator/specifications/ATL105/docs/test-validation-strategy/Core-Auth-Regression-Test-Validation-Strategy.md), [artifact storage policy](../../regression-artifact-validator/specifications/ATL105/docs/test-validation-strategy/ARTIFACT-STORAGE-POLICY.md)) |
| `schemas/` | JSON schemas for ATL105 |
| `test-input/` | **Immutable** AI runs (Run1…Run4). Never edit these. |
| `test-output/` | Independent baselines and validation evidence |
| `reports/` | Published reports, including the ATL105 validation Excel workbook |

## 7.3 How the framework works, end to end

```text
 ATL105 spec ──► Rule catalogs (kb) ──┐
                                      ▼
 AI run (BR/TS/TC/TD) ──► Intake ──► Validation engine ──► Verdict per test case
 (test-input, immutable)              (Java + scripts)      AI_DEFECT / DISAGREE /
                                                            ORACLE_GAP / AGREE
                                      ▲                            │
 Human reviewer decisions ──► Oracle register (versioned) ─────────┘
                                                                   ▼
                                                    Reports (md, json, xlsx) in test-output / md files
```

## 7.4 Running the framework (from the `regression-artifact-validator` folder)

```powershell
.\framework.ps1 -List                     # show all tasks
.\framework.ps1 -Task structure           # check folders, paths and contracts
.\framework.ps1 -Task test                # run all tests
.\framework.ps1 -Task test -Tests 'RepositoryStructureTest'   # run one test class
.\framework.ps1 -Task build -DryRun       # show the command without running it
```

Prerequisites: **Java**, **Maven**, **Python** and **Node.js** installed and on `PATH`. The launcher does **not** install anything. [REPO]

Some of the available tasks:

| Task | What it does |
|---|---|
| `build` | Build without running tests |
| `test` | Run all tests (or the selected ones) |
| `structure` | Check ownership boundaries, paths and contracts |
| `mastercard-review-build` / `-check` / `-test` | Build and verify the Mastercard review pack |
| `all-network-review-build` | Requirements and flow review across all networks |
| `new-format-sample-build` | Validate the new-format BR/TS/TC/TD sample |

---

# Part 8 – Your first two weeks: hands-on plan

| Day | Goal | Activity | Done when |
|---|---|---|---|
| 1 | Setup | Get repository access, install VS Code, Git, Java, Maven, Python and Node. Clone the repository and create your branch from `Develop`. | `git status` shows your branch |
| 2 | Payments basics | Read Parts 1–3 of this guide | You can draw the "card → shop → Fiserv → network → bank" flow |
| 3 | Run the framework | `.\framework.ps1 -List`, then `-Task structure` | The task finishes successfully |
| 4 | Read test data | Open 5 files in [test_data/](../../test_data); write down the transaction type and entry mode for each | You can explain each file in 2 lines |
| 5 | Technical KT | Read [Core-Auth-KT-Session.md](Core-Auth-KT-Session.md) | Score at least 70% on its quiz |
| 6–7 | Deep dive | [Core-Auth-Learning-Guide.md](Core-Auth-Learning-Guide.md), Modules 1–5 | You can count Segment 100's length |
| 8 | Linked flows | Compare `TD-TC-000422.step1.purchase.json` with `step2.reversal.json` | You can explain which values must carry over |
| 9 | Reports | Read a sample in `sample/` (for example the ATL105 TD validation summary) | You can explain one finding to your buddy |
| 10 | First contribution | Review one test case, write findings in a `.md` file, commit and open a PR to `Develop` | The PR is reviewed |

**Ask for help early.** In payments, a 10-minute question saves a 2-day defect.

---

# Part 9 – Career guide for the payments domain

## 9.1 Why payments is a great career choice

- **Stable:** people pay every day, in good and bad economies.
- **Global:** the skills transfer across countries (cards, ISO 8583 and ISO 20022 are global standards).
- **Growing:** real-time payments, digital wallets, tokenization, open banking, AI fraud detection.
- **Valuable niche:** people who know both **IT** and **payments** are rare and well paid.

## 9.2 Typical career paths

```text
            ┌─► Senior QE ──► QE Lead / Test Architect ──► QE Manager / Head of Quality
Trainee QE ─┤
(you)       ├─► Automation Engineer ──► SDET ──► Framework Architect
            ├─► Business Analyst (Payments) ──► Product Owner ──► Product Manager
            ├─► Developer (Java) ──► Payments Engineer ──► Solution Architect
            ├─► Certification Analyst (networks) ──► Scheme Compliance Specialist
            └─► AI Quality / AI Governance Engineer ──► AI Assurance Lead
```

| Role | What they do | Key skills |
|---|---|---|
| **QE / Test Engineer** | Test payment flows and find defects | Domain, test design, SQL, Jira |
| **Automation Engineer / SDET** | Build test frameworks like this one | Java/Python, Cucumber, CI/CD |
| **Payments Business Analyst** | Turn business needs into requirements (BRs) | Specs (ISO 8583, ATL105), communication |
| **Payments Developer** | Build authorization, switching and settlement systems | Java, messaging, databases, performance |
| **Certification Analyst** | Run Mastercard / Visa certification tests | Network rules, EMV, test tools |
| **Production Support / SRE** | Keep live payments running 24×7 | Logs, monitoring, incident handling |
| **Fraud / Risk Analyst** | Detect and prevent fraud | Data, rules, machine learning |
| **AI Quality Engineer** | Validate AI output, as this project does | Testing, data, AI basics, governance |

## 9.3 Skills roadmap

| Stage | Payments domain | IT / technical | Soft skills |
|---|---|---|---|
| **0–6 months** | Card flow, players, auth vs settlement, reversals, response codes, ATL105 basics | Git, JSON, PowerShell, Maven basics, reading Java, SQL basics | Ask good questions, take notes, write clear defects |
| **6–18 months** | EMV, debit vs credit, fleet, product codes, stand-in, totals, ISO 8583 | Write Java/Python tests, Cucumber, CI/CD, REST APIs/Postman | Present findings, estimate work |
| **18–36 months** | Network rules, certification, clearing and settlement, chargebacks, tokenization, PCI DSS | Framework design, performance testing, cloud basics, AI tools | Mentor juniors, lead a module, talk to stakeholders |
| **3+ years** | Real-time payments, ISO 20022, open banking, cross-border | Architecture, AI governance, data engineering | Lead teams, drive strategy |

## 9.4 Useful learning and certifications [INDUSTRY]

| Area | Options |
|---|---|
| Testing | ISTQB Foundation Level, then Agile Tester / Test Automation Engineer |
| Payments | Payments industry courses (for example from payments associations or Coursera/Udemy courses on card payments, EMV, ISO 8583 and ISO 20022) |
| Security | PCI DSS awareness (ask about internal training) |
| Agile | Scrum Master (PSM I / CSM) |
| Cloud | Azure Fundamentals (AZ-900) or AWS Cloud Practitioner |
| AI | Generative AI fundamentals and prompt engineering; AI risk and governance |
| Java | Oracle Java SE certification (optional) |

> Check internal Fiserv learning platforms first. Many courses are free for employees.

## 9.5 Habits of people who grow fast

1. **Read the spec, not only the summary.** Experts can quote the section number.
2. **Keep a personal glossary.** Add 3 new terms every day.
3. **Ask "why?"** For example: "Why must the reversal carry the approval number?" (So the host can find and cancel the right transaction.)
4. **Automate repeated work.** If you do it 3 times, script it.
5. **Write things down.** Good notes and Markdown reports make you visible.
6. **Commit small and often** (this repository asks for every 30 minutes).
7. **Share learnings** in team meetings or KT sessions. Teaching is the fastest way to learn.
8. **Build your story.** Keep a "brag document" of defects found, tools built and time saved for performance reviews and interviews.

## 9.6 How to talk about this project in an interview

> "I worked on a framework that independently validates AI-generated payment test artifacts (requirements, scenarios, test cases and ATL105 test data) for Fiserv's authorization host. I checked message segments, transaction flows such as purchase → reversal and time-out reversals, and traced every test back to its business requirement. The framework is built in Java with Maven, JUnit and Cucumber, plus Python and Node scripts, and it uses evidence and hashes so every verdict is auditable."

Common interview questions to prepare:

1. Explain the card payment flow end to end.
2. What is the difference between authorization and settlement?
3. What is a reversal, and why do time-out reversals exist?
4. What is EMV, and why is it more secure than the magnetic stripe?
5. What is partial approval?
6. What is ISO 8583? Name some fields.
7. How do you make sure a test case is traceable to a requirement?
8. How would you test AI-generated test cases?
9. What is PCI DSS? Name one thing a tester must never do with card data.
10. Explain a defect you found and how you proved it.

---

# Part 10 – Security, compliance and good habits

| Rule | Why |
|---|---|
| **Never use real card numbers** in tests, chats, emails or AI tools. Use test PANs only. | Real card data is regulated by PCI DSS. Leaks cause fines and harm customers. |
| **Never store CVV/CVC or clear PINs**, even in test notes | Forbidden by PCI DSS |
| **Mask PANs** in reports (for example `510388******3219`) | Least exposure |
| **Never commit secrets** (passwords, keys, tokens) to Git | Git history is permanent |
| **Do not paste confidential code or specs into public AI tools** | Company data protection |
| **Do not edit immutable inputs** (`test-input` AI runs) | Breaks audit and traceability |
| **Do not approve outcomes you did not independently review** | The framework's core principle |
| **Follow the branch rules** (never push to `main`) | Keeps releases stable |

---

# Part 11 – Quiz with answers

**Q1.** Who decides whether a card transaction is approved?
**A.** The **issuer** (the cardholder's bank). A network or host may stand in when the issuer is unavailable.

**Q2.** What is the difference between authorization and settlement?
**A.** Authorization *reserves* the money and says yes or no. Settlement *moves* the money later, usually in a batch.

**Q3.** Why do time-out reversals exist?
**A.** If the terminal gets no reply, it does not know whether the issuer approved. A time-out reversal cancels the possible approval so the customer is not charged without getting the goods.

**Q4.** In ATL105, what does `TransactionType` `8` mean?
**A.** Purchase reversal.

**Q5.** A reversal file contains `<ApprovalNumber from step 1 response>`. What does it mean?
**A.** It is a placeholder. At run time, it is replaced with the approval number returned by the original purchase. This links the two steps.

**Q6.** Table 005 says `051` (chip inserted) but Table 031 says `00`. Is that a defect?
**A.** It needs **review**. `00` is a valid code but does not say the terminal is chip-capable, which conflicts with chip insertion and the chip data. Raise it with evidence.

**Q7.** What is the BR → TS → TC → TD chain?
**A.** Business requirement → test scenario → test case → test data. Every item must trace back to the previous one.

**Q8.** What does `ORACLE_GAP` mean?
**A.** There is no independently approved expected result to compare with, so a human reviewer is needed.

**Q9.** Can you push your work to `main`?
**A.** No. Work on a child branch of `Develop` and merge through a pull request.

**Q10.** Name two things you must never do with card data.
**A.** Use real card numbers in tests, or store CVV/PIN in clear text. (Also: never paste card data into public tools.)

**Q11.** Which build tool and test libraries does the framework use?
**A.** Maven, with JUnit 5, AssertJ and Cucumber. It also uses Jackson for JSON and a JSON schema validator.

**Q12.** A Mastercard PAN usually starts with which digits?
**A.** `5` (51–55) or `2` (2221–2720).

---

# Part 12 – Glossary

| Term | Meaning |
|---|---|
| **Acquirer** | The company that serves merchants and connects them to card networks |
| **API** | A defined way for programs to talk to each other |
| **ARQC** | The chip's authorization request cryptogram |
| **ATL105** | BUYPASS message format validated by this project |
| **BIN** | The first 6–8 digits of a card number; identifies the issuer |
| **BR / TS / TC / TD** | Business Requirement / Test Scenario / Test Case / Test Data |
| **BUYPASS** | Fiserv's authorization host for merchants (especially petroleum and retail) |
| **CI/CD** | Continuous Integration / Continuous Delivery |
| **Clearing** | Sending final transaction details for settlement |
| **Cucumber / Gherkin** | BDD test tool / its plain-English syntax |
| **EMV** | Chip card standard |
| **Issuer** | The cardholder's bank |
| **ISO 8583** | Global card message standard |
| **ISO 20022** | Modern XML/JSON standard for bank payments |
| **JSON** | A text data format of keys and values |
| **Maven** | Java build tool |
| **MCC** | Merchant Category Code |
| **Oracle (testing)** | A trusted source of the correct expected result |
| **PAN** | Primary Account Number (card number) |
| **PCI DSS** | Card data security standard |
| **PR** | Pull request: a request to merge your branch |
| **PSPC** | Conexxus Payment System Product Codes |
| **Regression testing** | Re-testing to make sure changes did not break existing features |
| **Reversal** | Cancelling an earlier authorization |
| **SDET** | Software Development Engineer in Test |
| **Segment** | A group of fields in an ATL105 message (100, 101, 102, 111, 130, …) |
| **Settlement** | Actual movement of funds between banks |
| **SHA-256** | A fingerprint of a file used to prove it has not changed |
| **SME** | Subject Matter Expert |
| **Split tender** | Paying one purchase with two or more payment methods |
| **Stand-in** | Approving on behalf of an unavailable issuer |
| **TLV** | Tag–Length–Value data format used in EMV |
| **TOR** | Time-Out Reversal |
| **Tokenization** | Replacing the PAN with a substitute value |
| **UPI** | India's real-time mobile payment system |

---

### What to read next

1. [Core-Auth-KT-Session.md](Core-Auth-KT-Session.md): the technical KT session and quiz
2. [Core-Auth-Learning-Guide.md](Core-Auth-Learning-Guide.md): detailed modules and practice lab
3. [regression-artifact-validator/README.md](../../regression-artifact-validator/README.md): full framework commands
4. [Core-Auth-Regression-Test-Validation-Strategy.md](../../regression-artifact-validator/specifications/ATL105/docs/test-validation-strategy/Core-Auth-Regression-Test-Validation-Strategy.md): the test strategy

> *Welcome to payments. Learn the flow, respect the data, cite your sources, and keep asking "why?".*
