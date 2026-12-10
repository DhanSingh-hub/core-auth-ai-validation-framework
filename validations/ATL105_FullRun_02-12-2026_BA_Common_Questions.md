# ATL105 Full Run (02-12-2026): Common Questions for BA / SME

| | |
|---|---|
| **Source report** | [ATL105_FullRun_02-12-2026_All_BR_Defect_Summary.md](./ATL105_FullRun_02-12-2026_All_BR_Defect_Summary.md) |
| **Specification** | BUYPASS Platform ATL105 Message Format Specifications **2026-4** (October 09, 2026). Page numbers are PDF pages. |
| **Why this sheet** | The defect summary has **359 open-item rows** and **234 coverage-gap rows**, but the same questions repeat in every BR. This sheet asks each question **once**: **13 open questions + 5 coverage questions = 18 questions**. |
| **How to use it** | Answer each question once; the answer applies to every BR listed under it. [Appendix A](#appendix-a-which-questions-apply-to-each-br) shows which questions apply to each BR, with the matching S.No in the defect summary. |
| **Per-BR detail (if needed)** | [ATL105_FullRun_02-12-2026_BA_SME_Validation_and_Coverage_Gaps.md](./ATL105_FullRun_02-12-2026_BA_SME_Validation_and_Coverage_Gaps.md) |

**Words used in this sheet**

- **TC** = test case; **TD** = test-data file (the request message sent to BUYPASS).
- **Follow-on** = a later message that refers back to an earlier sale (completion, void/reversal, time-out reversal).
- **POS Entry Mode** = Segment 111, Table 005: how the card was read, e.g. `05` chip, `79` chip fallback to manual entry, `80` chip fallback to swipe, `82` contactless mobile device, `90` magnetic-stripe swipe, `10` credential on file.
- **AID** = the chip *Application ID* inside the EMV chip data; it identifies which network's chip application was used.
- **SME** = subject-matter expert (BUYPASS / payments).

## All 18 questions at a glance

### A. Inputs needed from the client — no test can run without these

| # | Topic | Question | Who answers | BRs | TCs affected | Answer / decision |
|---|---|---|---|---:|---:|---|
| [Q1](#q1-terminal-ids) | **Terminal IDs** | Give the BUYPASS-registered Terminal ID for each of the 9 test merchant profiles. | Client / BUYPASS | 101 | 38,067 of 38,458 | |
| [Q2](#q2-test-card-data) | **Test-card data** | Give the test-card details per network: card number, track data / expiry and, for PIN cards, the encrypted PIN block with its KSN. | Client | 100 | 25,120 | |
| [Q3](#q3-emv-chip-aid-per-network) | **EMV chip AID** | Give each network's own chip AID and chip data - 9 BRs borrow the MasterCard AID. | Client + SME | 9 | 1,538 | |

### B. Spec questions — the answer decides whether today's test data is right

| # | Topic | Question | Who answers | BRs | TCs affected | Answer / decision |
|---|---|---|---|---:|---:|---|
| [Q4](#q4-contactless-mobile-and-segment-123) | **Contactless mobile (`82`)** | Is every contactless-mobile transaction tokenized, so Segment 123 must be sent? | SME | 97 | 5,019 | |
| [Q5](#q5-expiry-format-on-follow-ons-after-a-keyed-original) | **Expiry on follow-ons** | After a keyed original, does the follow-on send the expiry as MMYY or YYMM? | SME | 9 | 798 | |
| [Q6](#q6-pinless-card-type-and-totals-bucket) | **PINless card type / totals** | Which Card Type does a PINless purchase use, and is it totalled under `CC` or `DB`? | SME | 17 | 272 | |
| [Q7](#q7-credential-on-file-for-star-and-accel-debit) | **Credential on File (`10`)** | Is entry mode `10` valid for STAR Debit, Accel Debit and STAR Signature Debit? | SME | 3 | 118 | |
| [Q8](#q8-mastercard-and-maestro-table-072) | **MasterCard Table 072** | Must MasterCard / Maestro follow-ons send the Transaction Link Identifier (Table 072)? | SME | 3 | 588 | |
| [Q9](#q9-walmart-mdex-ewic-or-ebt) | **Walmart MDEX** | Is Walmart MDEX tested as eWIC or as food-stamp EBT? | SME | 1 | 365 | |
| [Q10](#q10-eca-telecheck-segment-111-length) | **ECA/TeleCheck Segment 111** | ATL105 caps Segment 111 at 20, but the required tables need 26 - which rule applies? | SME | 2 | 289 | |

### C. Documents and execution method

| # | Topic | Question | Who answers | BRs | TCs affected | Answer / decision |
|---|---|---|---|---:|---:|---|
| [Q11](#q11-fleet-rules-in-the-petroleum-specification) | **Fleet rules** | Provide the Petroleum Industry Processing Specifications (or an SME review) for the fleet BRs. | BA + SME | 14 | 5,580 (all TCs of those BRs) | |
| [Q12](#q12-transarmor-specification) | **TransArmor** | Provide the ATL105 TransArmor specification update (or an SME review). | BA + SME | 2 | 47 | |
| [Q13](#q13-device-only-test-cases-in-brop) | **Device-only TCs** | Who runs or signs off the 156 device-behaviour TCs, and on which device or simulator? | BA + SME | 1 | 156 | |

### D. Coverage scope — add tests, or record an exclusion

| # | Topic | Question | Who answers | BRs | TCs affected | Answer / decision |
|---|---|---|---|---:|---:|---|
| [Q14](#q14-merchant-types-deferred-pending-sme) | **Deferred merchant types** | Are Supermarket, Utilities and Mail Order (and some unattended contexts) in scope? | Client + SME | 99 | none - 6,166 planned scenarios have no TCs | |
| [Q15](#q15-entry-modes-80-86-and-95-never-tested) | **Entry modes `80` / `86` / `95`** | Add tests for swipe fallback (`80`), contactless-to-contact (`86`) and chip read with unreliable CVV (`95`)? | SME | 22 | none exist | |
| [Q16](#q16-ebt-cash-benefit-never-tested) | **EBT Cash Benefit (`074`)** | Is EBT Cash Benefit in scope? Only food stamps (`073`) are tested. | Client + SME | 13 | none exist | |
| [Q17](#q17-no-dedicated-negative-test-per-rule) | **Rule-level negative tests** | Is happy-path-only rule coverage acceptable, or which rules need their own negative test? | BA + SME | 99 | 37,331 (indirect only) | |
| [Q18](#q18-data-element-checks-not-planned-in-brde) | **BRDE element checks** | Plan element checks for 11 segments and 5 check types, or record them as out of scope? | BA + SME | 1 | none exist | |

## The questions explained

Each question: **what we ask**, **in plain words**, **what ATL105 says**, **what the test cases do today**, **what we need back** and **who is affected**.

### Q1. Terminal IDs

**Question:** Please give us the BUYPASS-registered Terminal ID for each test merchant profile below.

**In plain words:** Every message carries a Terminal ID, and BUYPASS accepts only IDs it has assigned and set up. The run uses generated IDs that have the right layout but are not registered, so the host will not recognise them.

**What ATL105 says:** Element 102 (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**What the test cases use today:**

| Placeholder Terminal ID | Merchant profile in the run | TCs using it |
|---|---|---:|
| `JX41894821001` | M01 | 33,156 |
| `KC47645707001` | S-PETROLEUM-ATTENDED-01 | 2,576 |
| `JX41894821002` | M01 - second terminal | 2,239 |
| `QU36070249001` | S-HOSPITALITY-ATTENDED-01 | 1,093 |
| `PW50070866001` | S-MCC_5542-01 | 742 |
| `VZ15598162001` | S-PETROLEUM-UNATTENDED-01 | 450 |
| `AF01838889001` | S-MCC_6051-01 | 25 |
| `PQ51831035001` | S-MCC_6211-01 | 18 |
| `XX44361764001` | S-MCC_5552-01 | 7 |

A TC can use more than one ID (for example, M01's first and second terminal), so this column adds up to more than 38,067.

**What we need back:** a registered Terminal ID for each profile above. TransArmor load requests also need a Terminal ID whose first two characters are `++` (Element 102, p.417) - see [Q12](#q12-transarmor-specification).

**Affected:** all 101 sections (BR1-BR99, BRDE, BROP); **38,067 of 38,458 TCs**. **If not answered:** no TC can be executed.

### Q2. Test card data

**Question:** For each network / program, please give the client's test-card details: card number (PAN), track data with expiry and, for PIN-based cards, the encrypted PIN block with its DUKPT key serial number (KSN).

**In plain words:** Many TCs use stand-in card values that have the right format but are not real test cards, so they cannot be approved. PIN transactions also need a PIN block that was really encrypted with DUKPT.

**What ATL105 says:** Element 33 (p.382): *"Customer-keyed, must be encrypted using DUKPT."* and *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid or the device is out-of-sync with BUYPASS, the transaction is declined."*

**What the test cases use today:** stand-ins for Account Number (card number), Card Discretionary Block Data (track data / expiry), Encrypted PIN Block Data and Loyalty Account Number (only in BRDE). In **19 TCs** (one each in BR4, BR8, BR10, BR17, BR18, BR19, BR23, BR24, BR25, BR26, BR40, BR52, BR54, BR56, BR60, BR61, BR64, BR77, BRDE) the PIN-block stand-in is not even hexadecimal.

**What we need back:** one test-card profile per network / program. The chip data for [Q3](#q3-emv-chip-aid-per-network) can come from the same cards.

**Affected:** 100 sections (all except BROP); **25,120 TCs**. **If not answered:** these TCs cannot be executed.

### Q3. EMV chip AID per network

**Question:** For each network below, please provide the chip AID and the chip data (Segment 130) from the client's test card.

**In plain words:** Chip data must be exactly what the card gave the terminal, including the AID that identifies the network's chip application. In these BRs the chip data is borrowed from this run's MasterCard credit tests (AID `A0000000041010`), so it does not represent the network being tested. The TCs themselves mark this *"pending SME (SME-EMV-01)"*.

**What ATL105 says:** Element 190 (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface."* and *"the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)."*

**Example:** TC-014799 (BR8 PULSE Debit chip purchase) sends AID `A0000000041010` in Segment 130.

**Affected:**

| BR | Network / program | TCs with the MasterCard AID |
|---|---|---:|
| BR5 | Discover Network Credit | 244 |
| BR8 | PULSE Debit | 168 |
| BR10 | STAR Debit | 171 |
| BR19 | Accel Debit | 171 |
| BR26 | NYCE Debit | 168 |
| BR64 | Shazam Debit | 168 |
| BR78 | Wright Express Fleet | 161 |
| BR88 | STAR Signature Debit | 128 |
| BR94 | Voyager Fleet | 159 |
| **Total** | | **1,538** |

### Q4. Contactless mobile and Segment 123

**Question:** Is every Contactless Mobile Commerce Device transaction (POS Entry Mode `82`) *tokenized*? If yes, Segment 123 (NFC Payment Tokenization Data) must be added to these TCs.

**In plain words:** *Tokenized* means a token is sent instead of the real card number. ATL105 requires Segment 123 whenever tokenized data is used, but it does not say whether every entry-mode-`82` transaction is tokenized. Today these TCs do not send Segment 123 and are marked *"PENDING_SME - SME-SEG-123"*.

**What ATL105 says:** §11.1.1 (p.168), Segment 123: *"Contains data needed to process NFC tokenized transactions. It is required on all initial and recurring transactions involving tokenized data."* Appendix J (p.638): `82` = *"Contactless mobile commerce device"*.

**Example:** TC-009139 (BR3 MasterCard Credit) sends Table 005 = `821` and only Segments 100 and 111.

**Answer options:** **A** - always tokenized: add Segment 123 (the client supplies token data). **B** - not tokenized: keep the TCs as they are. **C** - only some cases: say which.

**Affected:** 97 BRs (all network BRs except BR13 ECA/ TeleCheck Service Check, BR33 First Data Loyalty solutions Loyalty); **5,019 TCs**.

### Q5. Expiry format on follow-ons after a keyed original

**Question:** When the original sale was keyed (manual entry, chip fallback to manual `79`, or credential on file `10`), should the follow-on send the expiry as **MMYY** (as keyed) or **YYMM** (storage format)?

**In plain words:** ATL105 has two rules that point different ways and does not say which one wins for a keyed original. The run is not consistent: some BRs switch to YYMM on the follow-on, others keep MMYY.

**What ATL105 says:**

- Element 12 (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*.
- §10.1.8.2 (p.94-95, credit) and §10.2.5.2 (p.105, debit) Track Support Requirements: for completions, purchase reversals, time-out reversals and cancellations the message should only contain *"the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)"*.
- Appendix J (p.638): *"The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions"* - so the follow-on still says "keyed".

**Example:** TC-011935 (BR1 American Express): the keyed Mail/Phone purchase sends expiry `1130` (MMYY) with Table 005 = `011`; the Mail/Phone reversal sends `3011` (YYMM) with Table 005 still `011`.

**What the test cases do today:**

| BR | Network / program | Follow-ons switched to YYMM | Follow-ons kept as MMYY |
|---|---|---:|---:|
| BR1 | American Express Credit | 135 | 0 |
| BR2 | Visa Credit | 135 | 0 |
| BR3 | MasterCard Credit | 137 | 0 |
| BR4 | MasterCard Fleet | 0 | 66 |
| BR5 | Discover Network Credit | 135 | 0 |
| BR10 | STAR Debit | 13 | 0 |
| BR14 | Moneris (Canada) Credit | 3 | 81 |
| BR19 | Accel Debit | 13 | 0 |
| BR88 | STAR Signature Debit | 0 | 80 |
| **Total** | | **571** | **227** |

**Answer options:** **A** - keep MMYY. **B** - use YYMM. Either way, all BRs will be aligned to the answer.

**Affected:** 9 BRs; **798 TCs**.

### Q6. PINless card type and totals bucket

**Question:** (1) Which Card Type code should a PINless POS Debit purchase use: `020` (Credit) or a debit code such as `011` / `012`? (2) In the device's Totals Request, should PINless purchases be counted under Card Label `CC` or `DB`?

**In plain words:** The PINless TCs send the purchase with Card Type `020` (Credit) and then count it in the totals under `CC` (MasterCard / Visa). ATL105 describes PINless as *debit* processing, and the Debit totals bucket is `DB`. ATL105 does not say which Card Type code a PINless purchase uses, so the right bucket is unclear.

**What ATL105 says:**

- §10.3.1 (p.106): *"PINless POS Debit cards allow certain POS Debit transactions to be processed without a PIN."*
- Appendix E (p.518): `011` = Debit checking, `012` = Debit saving, `020` = Credit.
- Element 13 Card Label (p.372-373): `CC` = MasterCard / Visa, `DB` = Debit. Totals Data Segment (p.237): *"Use Card Labels (in parentheses) instead of field numbers to identify total buckets."*

**Example:** TC-015290 (BR9 PULSE PINless): step 1 purchase Prompt Code `0` + `020`; step 2 Totals Request Card Label `CC`, count `00001`, amount `00001500`.

**Answer options:** **A** - `020` and `CC` are correct: no change. **B** - PINless belongs in `DB`: change the totals step (and confirm the Card Type code).

**Affected:** 17 PINless POS Debit BRs (16 TCs each); **272 TCs**: BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65, BR69, BR76, BR91, BR98.

### Q7. Credential on File for STAR and Accel debit

**Question:** Is POS Entry Mode `10` (Credential on File) valid for STAR Debit, Accel Debit and STAR Signature Debit transactions?

**In plain words:** Entry mode `10` means the merchant used card details already stored on file. Appendix J lists it for Visa, MasterCard, Discover and Amex **credit** (plus debit completions / reversals of a credit COF original). Element 12, however, describes COF transactions for Accel and STAR. So it is not clear whether these debit BRs should use `10`.

**What ATL105 says:**

- Appendix J footnote 2 (p.638): *"Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions where merchant or cardholder is initiating a transaction based on the credentials already stored on the file. The value is also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction."*
- Element 12 (p.372): *"For Accel and STAR: … Effective May 1, 2025, expiration date is optional for Accel and STAR transactions, where the merchant retrieves the payment details from the merchant’s internal customer database to submit the transaction. These credentials on file (COF) transactions include bill payment, recurring, and installment payment transactions."*

**Example:** TC-015761 (BR10 STAR Debit): Prompt Code `0` + `011` (Debit checking) with Table 005 = `101`.

**Answer options:** **A** - valid: keep. **B** - not valid: rework or remove these TCs.

**Affected:** BR10 STAR Debit (37), BR19 Accel Debit (36), BR88 STAR Signature Debit (45); **118 TCs**.

### Q8. MasterCard and Maestro Table 072

**Question:** Must every MasterCard / Maestro follow-on send Table 072 (Transaction Link Identifier), using the value returned in the original response?

**In plain words:** MasterCard returns a link ID in the original response, and ATL105 says merchants *should* keep it and send it back on later related transactions. Most follow-ons in these BRs do not send it. Because the spec says "should" (not "must"), the SME needs to say whether the tests must include it.

**What ATL105 says:** Appendix I, Table 072 (p.627-628): *"Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the value and send in request for subsequent transactions."*

**Example:** TC-008939 (BR3): swipe purchase, then purchase reversal; the reversal sends Tables 005, 031 and 029, but not 072.

| BR | Network / program | TCs with follow-ons missing 072 | TCs with TOR steps missing 072 | Follow-on steps that do send 072 |
|---|---|---:|---:|---:|
| BR3 | MasterCard Credit | 298 | 125 | 7 |
| BR4 | MasterCard Fleet | 138 | 72 | 3 |
| BR40 | Maestro Direct Debit | 152 | 60 | 4 |

**Answer options:** **A** - required: add Table 072 to every MasterCard / Maestro follow-on (value linked at run time from the original response). **B** - optional: no change.

**Affected:** 3 BRs; **588 TCs**.

### Q9. Walmart MDEX eWIC or EBT

**Question:** Should Walmart MDEX (BR57) be tested as **eWIC** or as **food-stamp EBT**?

**In plain words:** ATL105's authorizer list marks Walmart MDEX as a WIC authorizer, but the eWIC section names only three eWIC authorizers, and Walmart MDEX is not one of them. BR57 tests it as food-stamp EBT.

**What ATL105 says:** Appendix C (p.512): *"50 Walmart MDEX WIC"*. §10.5.5.4 (p.120): *"These specifications support the following eWIC Authorizers: eWIC Nevada (74), eWIC Kentucky (75), and ACS® WIC (83)."* eWIC prompt codes (p.120): `3086` eWIC Authorization, `S086` eWIC Authorization Cancellation, `E086` eWIC Balance Inquiry.

**What the test cases do today:** all 365 TCs use Card Type `073` (EBT food stamps): purchases, returns and balance inquiries.

**Answer options:** **A** - eWIC: rebuild BR57 with the eWIC prompt codes. **B** - food-stamp EBT: keep. (Linked to [Q16](#q16-ebt-cash-benefit-never-tested): with answer A, BR57's cash-benefit gap should be re-assessed.)

**Affected:** BR57 Walmart MDEX EBT; **365 TCs**.

### Q10. ECA TeleCheck Segment 111 length

**Question:** For ECA/TeleCheck requests, ATL105 gives Segment 111 a maximum length of **20**, but the two tables required on every transaction already make it **26**. Which rule applies?

**In plain words:** POS Entry Mode (Table 005) and Terminal Capability (Table 031) must be sent on all transactions. Together they make Segment 111 26 characters long: `111` + separator + `026` + separator + `005003xxx` + `031002xx` + separator. That is more than the stated maximum of 20.

**What ATL105 says:** §11.3.1 (p.177) lists Segment 111 with length **20**: *"Contains the ECA/ TeleCheck® service data required for all ECA/ TeleCheck®…"*. Appendix I (p.555): *"The POS Entry Mode field must be populated for all transactions…"*. Appendix I (p.569): *"Terminal Capability values must be populated for all transactions…"*.

**Example:** TC-016651 (BR13 check purchase) sends Segment 111 length `026` with Table 005 = `901` and Table 031 = `12`.

**Answer options:** **A** - send both tables (length 26); the limit of 20 is out of date. **B** - stay within 20 (the SME says which table to leave out).

**Affected:** BR13 ECA/ TeleCheck Service Check (120), BRDE Data Element Validation (shared part) (169); **289 TCs**.

### Q11. Fleet rules in the Petroleum specification

**Question:** Can BA provide the *BUYPASS® Platform Petroleum Industry Processing Specifications*, or arrange an SME review of the fleet content?

**In plain words:** ATL105 does not hold the fleet-card rules; it points to a separate document. This validation used ATL105 only, so fleet-specific content - Segment 101 prompts (for example odometer and vehicle number), product restrictions and authorizer-specific rules - has not been checked.

**What ATL105 says:** §10.6 (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*.

**Affected:** 14 fleet BRs, all their TCs (5,580): BR4 MasterCard Fleet (559), BR6 Valero Fleet (378), BR15 BUYPASS Fleet (380), BR16 Fleetcor2 Fleet (378), BR22 FleetCor Fleet (329), BR28 Cardlock (BP PayPoint) Fleet (378), BR29 Acormida (BP PayPoint) Fleet (378), BR31 COMDATA Fleet (368), BR63 WEX ISO Fleet (379), BR78 Wright Express Fleet (525), BR79 Gascard Fleet (378), BR85 WEX OTR Fleet (349), BR94 Voyager Fleet (472), BR96 Fleet One Fleet (329).

### Q12. TransArmor specification

**Question:** Can BA provide the *BUYPASS® Platform ATL105 Specification Updates for TransArmor Processing* document, or arrange an SME review?

**In plain words:** The TransArmor Key / Key ID load request (Segment 116) is defined only in that separate document. From ATL105 alone we could check only that the Terminal ID starts with `++`; the segment length (`059`), the 8-character hardware version and the Key ID could not be checked.

**What ATL105 says:** §11.7.5 (p.199) and §12.15 (p.253): *"For detailed information on TransArmor, refer the BUYPASS®_Platform_ATL105_Specification_Updates_for_TransArmor_Processing document, available on the Direct Platform Specifications Portal."*

**Affected:** BRDE - 45 TCs (2 positive, 8 boundary, 35 negative); BROP - 2 TCs (1 positive, 1 negative); **47 TCs**.

### Q13. Device only test cases in BROP

**Question:** Who will run or sign off the 156 device-behaviour TCs in BROP, and on which device or simulator?

**In plain words:** These TCs check what the terminal itself does. They have steps and device checkpoints instead of a request message (*"device-only / not composed - no request by design"*), so the BUYPASS host test harness cannot run them.

**Affected:** BROP - 156 of its 199 TCs (TC-052841 to TC-052996).

### Q14. Merchant types deferred pending SME

**Question:** Which of these merchant types are in scope for the client? For each one: generate TCs, or record a formal exclusion.

**In plain words:** The generator planned these scenarios but held them back with the reason *"deferred_pending_sme"*, so they have no TCs at all. Across the 99 network BRs, **6,166 of 11,769 planned scenarios (52%)** are affected.

**What ATL105 says:** Chapter 4, Supported Industries (p.50): General retail, Hospitality, Supermarket, Mail order, Utilities, Petroleum.

| Merchant context | Scenarios with no TCs | BRs |
|---|---:|---|
| Supermarket - attended | 2,108 | all 99 network BRs |
| Utilities - attended | 2,108 | all 99 network BRs |
| Mail Order - attended | 1,716 | 81 BRs (all except BR1, BR2, BR3, BR5, BR7, BR14, BR21, BR30, BR32, BR34, BR35, BR39, BR62, BR82, BR89, BR93, BR95, BR99) |
| General Retail - unattended | 56 | 6 BRs (BR1, BR2, BR3, BR4, BR5, BR14) |
| Hospitality - unattended | 56 | 6 BRs (BR1, BR2, BR3, BR4, BR5, BR14) |
| Supermarket - unattended | 56 | 6 BRs (BR1, BR2, BR3, BR4, BR5, BR14) |
| Utilities - unattended | 56 | 6 BRs (BR1, BR2, BR3, BR4, BR5, BR14) |
| Mail Order - unattended | 10 | 1 BR (BR4) |
| **Total** | **6,166** | |

### Q15. Entry modes 80 86 and 95 never tested

**Question:** For these EMV-capable BRs, should positive TCs be added for POS Entry Modes `80`, `86` and `95`, or should the modes be recorded as not applicable?

**In plain words:** None of these BRs has an approved (positive) test with these modes. In the 15 BRs that never use `80`, all 739 chip-fallback TCs use `79` (fallback to manual entry); none tests a chip card being swiped. The other 7 BRs already test swipe fallback `80` (421 TCs) and miss only `86` and `95`.

**What ATL105 says:** Appendix J (p.638): `80` = *"Chip card capable – unaltered track data read (used for contact EMV fall back to swiped)"*; `86` = *"Dual interface contactless chip to contact chip"*; `95` = *"Integrated circuit card (ICC) read – CVV data unreliable"*. §10.14.4 EMV Fallback (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*.

| Modes never used in a positive TC | BRs |
|---|---|
| `80`, `86`, `95` | 15: BR1 American Express Credit, BR2 Visa Credit, BR3 MasterCard Credit, BR4 MasterCard Fleet, BR5 Discover Network Credit, BR9 PULSE PINless POS Debit, BR11 STAR PINless POS Debit, BR20 Accel PINless POS Debit, BR27 NYCE PINless POS Debit, BR41 Maestro Direct PINless POS Debit, BR55 Interlink PINless POS Debit, BR65 Shazam PINless POS Debit, BR78 Wright Express Fleet, BR88 STAR Signature Debit, BR94 Voyager Fleet |
| `86`, `95` | 7: BR8 PULSE Debit, BR10 STAR Debit, BR19 Accel Debit, BR26 NYCE Debit, BR40 Maestro Direct Debit, BR54 Interlink Debit, BR64 Shazam Debit |

**Answer options:** **A** - add at least one positive TC per missing mode. **B** - record the mode as not applicable for the BR, with the reason.

**Affected:** 22 BRs; no TCs exist for these modes.

### Q16. EBT Cash Benefit never tested

**Question:** Is EBT Cash Benefit (Card Type `074`) in scope? If yes, TCs are needed for Cash Benefit Purchase, Cash Benefit Purchase with Cash Back, Cash Benefit Reversal (Void) and Cash Benefit Balance Inquiry.

**In plain words:** ATL105 EBT supports two tender types: food stamps and cash benefits. Every EBT TC in the run uses food stamps (`073`); cash benefit (`074`) is never tested, and the run's own coverage report lists `074` as missing.

**What ATL105 says:** §10.5.1.5 (p.112): *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*. §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Appendix E (p.519): `073` = EBT food stamps, `074` = EBT cash benefits.

**Affected:** 13 EBT BRs: BR38 A Toda Hora Banco Popular EBT, BR57 Walmart MDEX EBT, BR58 Bank of America/Deluxe EBT, BR59 Transactive EBT (Texas) EBT, BR66 Deluxe EBT, BR67 Transactive EBT (Illinois) EBT, BR70 A Toda Hora Global EBT, BR71 Northeast Coalition of States EBT, BR72 Western States EBT Association EBT, BR73 Southern Alliance of States EBT, BR74 Lockheed Martin INS EBT, BR83 ACS Direct EBT, BR86 EDS EBT. Linked to [Q9](#q9-walmart-mdex-ewic-or-ebt) for BR57.

### Q17. No dedicated negative test per rule

**Question:** Is it acceptable that ATL105 rules are only checked inside positive tests? If not, which high-risk rules need their own negative test?

**In plain words:** For each network BR the generator linked between 179 and 807 ATL105 request rules, but none of them has a test of its own (`tested_by_own_test_case` = 0 in every BR). A positive test shows that a correct value is accepted; it never shows that a wrong value is rejected.

**Suggested starting list (from the defect summary):** mandatory segments, Prompt Code, amounts, entry mode, expiry.

**Affected:** 99 network BRs.

### Q18. Data element checks not planned in BRDE

**Question:** Should data-element checks be planned for the segments and check types below, or recorded as out of scope?

**In plain words:** The shared data-element part (BRDE) gives no length, character-type or valid-value check to 11 segments, and 5 kinds of checks were never generated.

- **Segments with no checks:** 101 Fleet, 103 EBT Data, 104 Purchase Card Data, 108 Loyalty Card Data, 114 SKU Data, 123 NFC Payment Tokenization Data, 135 Moneris Data (Request), 145 Enhanced Fleet Request, 151 InComm Market Basket Data, 153 Network Token Data Request, 156 EV Charging Data.
- **Check types not generated:** Field Separator faults; Appendix I sub-table ID / sub-table length faults; EMV tag-level (TLV) faults inside EMV Chip Data; Chapter 11 conditional (`C`) fields - the run asks for an SME list of the conditions; an invalid code in one position of a composite field (Prompt Code positions 1 / 2-4, Table 005 positions 1-2 / 3).
- **Already accepted, not a gap:** Segment 143 Tax by Product Data - ATL105 says it *"should only be included if instructed by your account manager"* (p.168).

**Affected:** BRDE.

## Appendix A: Which questions apply to each BR

Numbers in brackets are the S.No of the matching row in the defect summary.

| BR | Network / program | TCs | Open questions | Coverage questions |
|---|---|---:|---|---|
| BR1 | American Express Credit | 811 | Q1 (5), Q2 (6), Q4 (8), Q5 (7) | Q14 (2), Q15 (3), Q17 (4) |
| BR2 | Visa Credit | 844 | Q1 (13), Q2 (14), Q4 (16), Q5 (15) | Q14 (10), Q15 (11), Q17 (12) |
| BR3 | MasterCard Credit | 839 | Q1 (23), Q2 (24), Q4 (26), Q5 (25), Q8 (22) | Q14 (19), Q15 (20), Q17 (21) |
| BR4 | MasterCard Fleet | 559 | Q1 (34), Q2 (35), Q4 (38), Q5 (36), Q8 (33), Q11 (37) | Q14 (30), Q15 (31), Q17 (32) |
| BR5 | Discover Network Credit | 820 | Q1 (45), Q2 (46), Q3 (47), Q4 (49), Q5 (48) | Q14 (42), Q15 (43), Q17 (44) |
| BR6 | Valero Fleet | 378 | Q1 (55), Q2 (56), Q4 (58), Q11 (57) | Q14 (53), Q17 (54) |
| BR7 | Valero Proprietary | 373 | Q1 (64), Q2 (65), Q4 (66) | Q14 (62), Q17 (63) |
| BR8 | PULSE Debit | 412 | Q1 (72), Q2 (73), Q3 (74), Q4 (75) | Q14 (69), Q15 (70), Q17 (71) |
| BR9 | PULSE PINless POS Debit | 280 | Q1 (88), Q2 (89), Q4 (91), Q6 (90) | Q14 (85), Q15 (86), Q17 (87) |
| BR10 | STAR Debit | 447 | Q1 (97), Q2 (98), Q3 (99), Q4 (102), Q5 (100), Q7 (101) | Q14 (94), Q15 (95), Q17 (96) |
| BR11 | STAR PINless POS Debit | 280 | Q1 (115), Q2 (116), Q4 (118), Q6 (117) | Q14 (112), Q15 (113), Q17 (114) |
| BR12 | Certegy Check | 177 | Q1 (128), Q2 (129), Q4 (130) | Q14 (126), Q17 (127) |
| BR13 | ECA/ TeleCheck Service Check | 178 | Q1 (141), Q2 (142), Q10 (143) | Q14 (139), Q17 (140) |
| BR14 | Moneris (Canada) Credit | 476 | Q1 (147), Q2 (148), Q4 (150), Q5 (149) | Q14 (145), Q17 (146) |
| BR15 | BUYPASS Fleet | 380 | Q1 (156), Q2 (157), Q4 (159), Q11 (158) | Q14 (154), Q17 (155) |
| BR16 | Fleetcor2 Fleet | 378 | Q1 (165), Q2 (166), Q4 (168), Q11 (167) | Q14 (163), Q17 (164) |
| BR17 | InComm Stored Value | 555 | Q1 (179), Q2 (180), Q4 (181) | Q14 (177), Q17 (178) |
| BR18 | Safeway Stored Value | 542 | Q1 (192), Q2 (193), Q4 (194) | Q14 (190), Q17 (191) |
| BR19 | Accel Debit | 446 | Q1 (200), Q2 (201), Q3 (202), Q4 (205), Q5 (203), Q7 (204) | Q14 (197), Q15 (198), Q17 (199) |
| BR20 | Accel PINless POS Debit | 279 | Q1 (218), Q2 (219), Q4 (221), Q6 (220) | Q14 (215), Q15 (216), Q17 (217) |
| BR21 | Texaco Proprietary | 373 | Q1 (228), Q2 (229), Q4 (230) | Q14 (226), Q17 (227) |
| BR22 | FleetCor Fleet | 329 | Q1 (236), Q2 (237), Q4 (239), Q11 (238) | Q14 (234), Q17 (235) |
| BR23 | NetSpend Stored Value | 542 | Q1 (251), Q2 (252), Q4 (253) | Q14 (249), Q17 (250) |
| BR24 | ESI Loyalty (Canada) Stored Value | 542 | Q1 (265), Q2 (266), Q4 (267) | Q14 (263), Q17 (264) |
| BR25 | Everywhere Gift Card Stored Value | 542 | Q1 (279), Q2 (280), Q4 (281) | Q14 (277), Q17 (278) |
| BR26 | NYCE Debit | 412 | Q1 (287), Q2 (288), Q3 (289), Q4 (290) | Q14 (284), Q15 (285), Q17 (286) |
| BR27 | NYCE PINless POS Debit | 280 | Q1 (303), Q2 (304), Q4 (306), Q6 (305) | Q14 (300), Q15 (301), Q17 (302) |
| BR28 | Cardlock (BP PayPoint) Fleet | 378 | Q1 (312), Q2 (313), Q4 (315), Q11 (314) | Q14 (310), Q17 (311) |
| BR29 | Acormida (BP PayPoint) Fleet | 378 | Q1 (321), Q2 (322), Q4 (324), Q11 (323) | Q14 (319), Q17 (320) |
| BR30 | Citi Proprietary | 373 | Q1 (331), Q2 (332), Q4 (333) | Q14 (329), Q17 (330) |
| BR31 | COMDATA Fleet | 368 | Q1 (340), Q2 (341), Q4 (343), Q11 (342) | Q14 (338), Q17 (339) |
| BR32 | Sun Oil Proprietary | 373 | Q1 (350), Q2 (351), Q4 (352) | Q14 (348), Q17 (349) |
| BR33 | First Data Loyalty solutions Loyalty | 234 | Q1 (359), Q2 (360) | Q14 (357), Q17 (358) |
| BR34 | ECA/TeleCheck Debit Proprietary | 373 | Q1 (367), Q2 (368), Q4 (369) | Q14 (365), Q17 (366) |
| BR35 | HSBC Direct Proprietary | 373 | Q1 (376), Q2 (377), Q4 (378) | Q14 (374), Q17 (375) |
| BR36 | A Toda Hora Banco Popular Debit | 253 | Q1 (383), Q2 (384), Q4 (385) | Q14 (381), Q17 (382) |
| BR37 | A Toda Hora Banco Popular PINless POS Debit | 279 | Q1 (397), Q2 (398), Q4 (400), Q6 (399) | Q14 (395), Q17 (396) |
| BR38 | A Toda Hora Banco Popular EBT | 365 | Q1 (410), Q2 (411), Q4 (412) | Q14 (407), Q16 (408), Q17 (409) |
| BR39 | Car Care Proprietary | 373 | Q1 (419), Q2 (420), Q4 (421) | Q14 (417), Q17 (418) |
| BR40 | Maestro Direct Debit | 424 | Q1 (428), Q2 (429), Q4 (430), Q8 (427) | Q14 (424), Q15 (425), Q17 (426) |
| BR41 | Maestro Direct PINless POS Debit | 288 | Q1 (443), Q2 (444), Q4 (446), Q6 (445) | Q14 (440), Q15 (441), Q17 (442) |
| BR42 | Bank of America PayPoint Debit | 253 | Q1 (451), Q2 (452), Q4 (453) | Q14 (449), Q17 (450) |
| BR43 | Bank of America PayPoint PINless POS Debit | 279 | Q1 (465), Q2 (466), Q4 (468), Q6 (467) | Q14 (463), Q17 (464) |
| BR44 | Wells Fargo PayPoint Debit | 253 | Q1 (473), Q2 (474), Q4 (475) | Q14 (471), Q17 (472) |
| BR45 | Wells Fargo PayPoint PINless POS Debit | 279 | Q1 (487), Q2 (488), Q4 (490), Q6 (489) | Q14 (485), Q17 (486) |
| BR46 | Bank of America Direct Debit | 253 | Q1 (495), Q2 (496), Q4 (497) | Q14 (493), Q17 (494) |
| BR47 | Bank of America Direct PINless POS Debit | 279 | Q1 (509), Q2 (510), Q4 (512), Q6 (511) | Q14 (507), Q17 (508) |
| BR48 | ConnectPay Debit | 253 | Q1 (517), Q2 (518), Q4 (519) | Q14 (515), Q17 (516) |
| BR49 | ConnectPay PINless POS Debit | 279 | Q1 (531), Q2 (532), Q4 (534), Q6 (533) | Q14 (529), Q17 (530) |
| BR50 | Wells Fargo Direct Debit | 253 | Q1 (539), Q2 (540), Q4 (541) | Q14 (537), Q17 (538) |
| BR51 | Wells Fargo Direct PINless POS Debit | 279 | Q1 (553), Q2 (554), Q4 (556), Q6 (555) | Q14 (551), Q17 (552) |
| BR52 | PayPoint Stored Value | 542 | Q1 (568), Q2 (569), Q4 (570) | Q14 (566), Q17 (567) |
| BR53 | PayPoint Check | 177 | Q1 (580), Q2 (581), Q4 (582) | Q14 (578), Q17 (579) |
| BR54 | Interlink Debit | 413 | Q1 (588), Q2 (589), Q4 (590) | Q14 (585), Q15 (586), Q17 (587) |
| BR55 | Interlink PINless POS Debit | 279 | Q1 (603), Q2 (604), Q4 (606), Q6 (605) | Q14 (600), Q15 (601), Q17 (602) |
| BR56 | HRS Stored Value | 542 | Q1 (618), Q2 (619), Q4 (620) | Q14 (616), Q17 (617) |
| BR57 | Walmart MDEX EBT | 365 | Q1 (630), Q2 (631), Q4 (633), Q9 (632) | Q14 (627), Q16 (628), Q17 (629) |
| BR58 | Bank of America/Deluxe EBT | 365 | Q1 (643), Q2 (644), Q4 (645) | Q14 (640), Q16 (641), Q17 (642) |
| BR59 | Transactive EBT (Texas) EBT | 365 | Q1 (655), Q2 (656), Q4 (657) | Q14 (652), Q16 (653), Q17 (654) |
| BR60 | The Home Depot Gift Card Stored Value | 542 | Q1 (669), Q2 (670), Q4 (671) | Q14 (667), Q17 (668) |
| BR61 | First Data Standard Gift Card Stored Value | 542 | Q1 (683), Q2 (684), Q4 (685) | Q14 (681), Q17 (682) |
| BR62 | HSBC PayPoint Proprietary | 373 | Q1 (692), Q2 (693), Q4 (694) | Q14 (690), Q17 (691) |
| BR63 | WEX ISO Fleet | 379 | Q1 (701), Q2 (702), Q4 (704), Q11 (703) | Q14 (699), Q17 (700) |
| BR64 | Shazam Debit | 412 | Q1 (710), Q2 (711), Q3 (712), Q4 (713) | Q14 (707), Q15 (708), Q17 (709) |
| BR65 | Shazam PINless POS Debit | 279 | Q1 (726), Q2 (727), Q4 (729), Q6 (728) | Q14 (723), Q15 (724), Q17 (725) |
| BR66 | Deluxe EBT | 365 | Q1 (739), Q2 (740), Q4 (741) | Q14 (736), Q16 (737), Q17 (738) |
| BR67 | Transactive EBT (Illinois) EBT | 365 | Q1 (751), Q2 (752), Q4 (753) | Q14 (748), Q16 (749), Q17 (750) |
| BR68 | A Toda Hora Global Debit | 253 | Q1 (758), Q2 (759), Q4 (760) | Q14 (756), Q17 (757) |
| BR69 | A Toda Hora Global PINless POS Debit | 279 | Q1 (772), Q2 (773), Q4 (775), Q6 (774) | Q14 (770), Q17 (771) |
| BR70 | A Toda Hora Global EBT | 365 | Q1 (785), Q2 (786), Q4 (787) | Q14 (782), Q16 (783), Q17 (784) |
| BR71 | Northeast Coalition of States EBT | 365 | Q1 (797), Q2 (798), Q4 (799) | Q14 (794), Q16 (795), Q17 (796) |
| BR72 | Western States EBT Association EBT | 365 | Q1 (809), Q2 (810), Q4 (811) | Q14 (806), Q16 (807), Q17 (808) |
| BR73 | Southern Alliance of States EBT | 365 | Q1 (821), Q2 (822), Q4 (823) | Q14 (818), Q16 (819), Q17 (820) |
| BR74 | Lockheed Martin INS EBT | 365 | Q1 (833), Q2 (834), Q4 (835) | Q14 (830), Q16 (831), Q17 (832) |
| BR75 | Credit Union 24-FID Debit | 253 | Q1 (840), Q2 (841), Q4 (842) | Q14 (838), Q17 (839) |
| BR76 | Credit Union 24-FID PINless POS Debit | 279 | Q1 (854), Q2 (855), Q4 (857), Q6 (856) | Q14 (852), Q17 (853) |
| BR77 | Stored Value Systems Stored Value | 542 | Q1 (869), Q2 (870), Q4 (871) | Q14 (867), Q17 (868) |
| BR78 | Wright Express Fleet | 525 | Q1 (880), Q2 (881), Q3 (882), Q4 (884), Q11 (883) | Q14 (877), Q15 (878), Q17 (879) |
| BR79 | Gascard Fleet | 378 | Q1 (891), Q2 (892), Q4 (894), Q11 (893) | Q14 (889), Q17 (890) |
| BR80 | Nevada EBT | 372 | Q1 (905), Q2 (906), Q4 (907) | Q14 (903), Q17 (904) |
| BR81 | Kentucky EBT | 372 | Q1 (918), Q2 (919), Q4 (920) | Q14 (916), Q17 (917) |
| BR82 | Sinclair Proprietary | 373 | Q1 (927), Q2 (928), Q4 (929) | Q14 (925), Q17 (926) |
| BR83 | ACS Direct EBT | 365 | Q1 (939), Q2 (940), Q4 (941) | Q14 (936), Q16 (937), Q17 (938) |
| BR84 | BUYCheck Check | 177 | Q1 (951), Q2 (952), Q4 (953) | Q14 (949), Q17 (950) |
| BR85 | WEX OTR Fleet | 349 | Q1 (960), Q2 (961), Q4 (963), Q11 (962) | Q14 (958), Q17 (959) |
| BR86 | EDS EBT | 365 | Q1 (973), Q2 (974), Q4 (975) | Q14 (970), Q16 (971), Q17 (972) |
| BR87 | ACS WIC EBT | 372 | Q1 (986), Q2 (987), Q4 (988) | Q14 (984), Q17 (985) |
| BR88 | STAR Signature Debit | 447 | Q1 (995), Q2 (996), Q3 (997), Q4 (1000), Q5 (998), Q7 (999) | Q14 (992), Q15 (993), Q17 (994) |
| BR89 | Comdata Corporation Proprietary | 373 | Q1 (1007), Q2 (1008), Q4 (1009) | Q14 (1005), Q17 (1006) |
| BR90 | Optis (Omaha) Cycle Debit | 253 | Q1 (1014), Q2 (1015), Q4 (1016) | Q14 (1012), Q17 (1013) |
| BR91 | Optis (Omaha) Cycle PINless POS Debit | 279 | Q1 (1028), Q2 (1029), Q4 (1031), Q6 (1030) | Q14 (1026), Q17 (1027) |
| BR92 | LML Check Service Check | 177 | Q1 (1041), Q2 (1042), Q4 (1043) | Q14 (1039), Q17 (1040) |
| BR93 | Alliance Data Systems Proprietary | 373 | Q1 (1050), Q2 (1051), Q4 (1052) | Q14 (1048), Q17 (1049) |
| BR94 | Voyager Fleet | 472 | Q1 (1061), Q2 (1062), Q3 (1063), Q4 (1065), Q11 (1064) | Q14 (1058), Q15 (1059), Q17 (1060) |
| BR95 | Unocal Corporation Proprietary | 373 | Q1 (1072), Q2 (1073), Q4 (1074) | Q14 (1070), Q17 (1071) |
| BR96 | Fleet One Fleet | 329 | Q1 (1081), Q2 (1082), Q4 (1084), Q11 (1083) | Q14 (1079), Q17 (1080) |
| BR97 | Jeanie Direct Debit | 253 | Q1 (1089), Q2 (1090), Q4 (1091) | Q14 (1087), Q17 (1088) |
| BR98 | Jeanie Direct PINless POS Debit | 279 | Q1 (1103), Q2 (1104), Q4 (1106), Q6 (1105) | Q14 (1101), Q17 (1102) |
| BR99 | Optum Proprietary | 373 | Q1 (1113), Q2 (1114), Q4 (1115) | Q14 (1111), Q17 (1112) |
| BRDE | Data Element Validation (shared part) | 928 | Q1 (1128), Q2 (1129), Q10 (1130), Q12 (1131) | Q18 (1127) |
| BROP | Terminal & Host Operations (shared part) | 199 | Q1 (1137), Q12 (1138), Q13 (1139) | - |

## Appendix B: Labels used in the defect summary

| Question | Label in the defect summary | Rows (one per BR) |
|---|---|---:|
| [Q1](#q1-terminal-ids) | Open item: waiting for client value (placeholder terminal) | 101 |
| [Q2](#q2-test-card-data) | Open item: waiting for client value (test-card data) | 100 |
| [Q3](#q3-emv-chip-aid-per-network) | Open item: needs SME / client (EMV AID pending) | 9 |
| [Q4](#q4-contactless-mobile-and-segment-123) | Open item: needs SME confirmation (tokenization) | 97 |
| [Q5](#q5-expiry-format-on-follow-ons-after-a-keyed-original) | Open item: needs SME confirmation (spec conflict) | 9 |
| [Q6](#q6-pinless-card-type-and-totals-bucket) | Open item: needs SME confirmation (PINless card type / label) | 17 |
| [Q7](#q7-credential-on-file-for-star-and-accel-debit) | Open item: needs SME confirmation (COF applicability) | 3 |
| [Q8](#q8-mastercard-and-maestro-table-072) | Open item: needs SME confirmation (recommended table) | 3 |
| [Q9](#q9-walmart-mdex-ewic-or-ebt) | Open item: needs SME confirmation (program of authorizer) | 1 |
| [Q10](#q10-eca-telecheck-segment-111-length) | Open item: spec conflict (segment maximum) | 2 |
| [Q11](#q11-fleet-rules-in-the-petroleum-specification) | Open item: external specification (Petroleum spec) | 14 |
| [Q12](#q12-transarmor-specification) | Open item: needs SME / spec (layout in separate TransArmor document) | 2 |
| [Q13](#q13-device-only-test-cases-in-brop) | Open item: needs device / SME execution (no request by design) | 1 |
| [Q14](#q14-merchant-types-deferred-pending-sme) | Coverage gap (scenarios deferred) | 99 |
| [Q15](#q15-entry-modes-80-86-and-95-never-tested) | Coverage gap (spec entry modes never tested) | 22 |
| [Q16](#q16-ebt-cash-benefit-never-tested) | Coverage gap (supported transaction never tested) | 13 |
| [Q17](#q17-no-dedicated-negative-test-per-rule) | Coverage gap (no dedicated test per spec rule) | 99 |
| [Q18](#q18-data-element-checks-not-planned-in-brde) | Coverage gap (no element checks planned) | 1 |
| **Total** | | **593** |
