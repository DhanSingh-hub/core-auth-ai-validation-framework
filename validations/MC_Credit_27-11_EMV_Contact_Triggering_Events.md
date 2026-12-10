# Triggering Events – MasterCard Credit EMV Contact Chip Purchase/Capture (Merchant 01)

- **Spec:** BUYPASS ATL105 Message Format Specifications v2026-4 (October 09, 2026). `p.N` = PDF page number, the same numbering the test cases use.
- **Run:** `mastercard_credit_27-11` · BR-12B94100 · Scenario SC-ATL105-93D7F6A8 (General Retail · attended POS) · entry code 05
- **Abbreviations:** DE = data element, S = data segment, table = S111 Variable Information table.

## Summary

| Test case | Extra data sent | Why the terminal sends it (trigger) | Test data |
|---|---|---|---|
| TC-008855 – Currency Code Information | Table 006 = `840` | Reports the currency of the country where the sale happens | Correct |
| TC-008856 – User Data Information | Table 014 = `733174252534635` | Merchant attaches its own reference and wants it echoed back | Correct, but the expected result misses the echo |
| TC-008857 – Card Acceptor Terminal Identifier Information | Table 018 = `5488` | Identifies which POS lane/register behind the Terminal ID made the sale | Wrong value for a single-lane terminal (should be `001`) |
| TC-008858 – Point-of-Service Terminal Capability Codes | Table 031 = `12` | None – sent on every transaction | Duplicate of TC-008853 |
| TC-008859 – Fraud Enhanced Data | Table 039 = `98931626` | Merchant shares the last change date of the customer's registered profile for fraud screening | Not a valid `DDMMCCYY` date |

## Common triggering event (all five test cases)

1. **What starts it:** the cardholder inserts a MasterCard credit chip card into the contact reader of an attended general-retail POS (Merchant 01) to pay $15.00 (contact chip, p.159).
2. **Terminal decision:** the MasterCard application (AID `A0000000041010`) is selected, signature is the cardholder check (`9F34 = 5E0302`), and the card returns an online request (`9F27 = 80`), so the terminal must go online.
3. **Message sent:** EMV Financial Transaction Request (11.8.1, p.204–207):
   - DS1: `ATL105`, 03 segments
   - S100: Terminal ID `JX41894821001`, Prompt Code `0020` (Transaction Type 0 POS Purchase/Capture, p.545 + Card Type 020 Credit, p.518), Nonfuel Amount `1500`, Partial Approval Indicator `1`
   - S111, always present: table 005 = `051` (05 chip read + 1 PIN capable, p.638–639), table 031 = `12` (p.569), table 030 = `0100000004` (attended, card present, ECR – p.568, p.690–696)
   - S130: CA Public Key File Checksum, card sequence number `001`, 147-byte chip data (AID present, no tag 5A/57 – p.478), `EMVYES` (p.701)
4. **Expected host response** (11.8.2, p.208–211): DE83 = `0` Approved–Purchase/Capture (p.404); DE7 = `03` MasterCard (p.511); DE6 = `1500`; DE5 approval number; DE86 sequence number echoed; S131 echoes the checksum (p.272).
5. **What can follow:** nothing on approval. No response within 30 seconds → Time-out Reversal (p.40–42).

Each test case below adds one S111 table to this base request (except TC-008858). The sections cover why the terminal sends that table, the spec rule, and what to check.

---

## TC-008855 – Currency Code Information → approved

| | |
|---|---|
| **Triggering event** | Cardholder inserts the card → the terminal sends the purchase with the **currency of the country where the sale takes place**: table 006 = `840` (US dollar). |
| **Why the terminal sends it** | Table 006 *"identifies the currency of the country in which the transaction originated. [Default value: 840 (United States)]"* (p.555). The chip data already says US dollars (`5F2A = 0840`, `9F1A = 0840`). |
| **Spec rule that decides the outcome** | DE20 (p.376): *"If not sent in Transaction Request, the value defaults to 840 … This field will be ignored during transaction processing. Due to totaling restrictions, all transactions for a given merchant will use the currency associated with that merchant."* |
| **Expected host response** | Approved, with the same outcome and amount as TC-008853 (the same sale without table 006). |
| **Test data check** | Table 006 = `840`, length `003` – correct. S111 length `051` – correct. |
| **Notes** | The metadata marks `840` as "TODO_CLIENT_VALUE", but the spec default `840` is correct for a US-dollar merchant. Spec refs p.572 (table 032 sub-tables) and p.83 don't cover currency; cite p.376, p.426, p.555, p.674–682 instead. **Open:** the "ignored" rule is written on DE20, which formally sits in the Totals segment (p.236); BA/SME to confirm it also covers table 006. |

## TC-008856 – User Data Information → approved

| | |
|---|---|
| **Triggering event** | Cardholder inserts the card → the terminal sends the purchase with the **merchant's own reference data** (table 014), so the merchant gets it back in the response. |
| **Why the terminal sends it** | Table 014 *"Identifies user data information in the request. This user data is not forwarded to the issuer. The data is echoed back in the response."* – up to 15 alphanumeric characters (p.559), e.g. an invoice, receipt or order reference. |
| **Expected host response** | Approved (the issuer never sees the data, so it cannot affect approval). **And** the response sets the Additional Information flag (DE115) and returns S112 with table 011 "User Data Information" echoing `733174252534635`, left-justified and space-filled to 15 (p.654, p.210–211). |
| **Test data check** | Table 014 = `733174252534635` (15 characters = maximum) – correct. Length `015` – correct (DE112 is always 3 digits, p.425). S111 length `063` – correct. |
| **Notes** | The expected result only checks DE83 = 0; the echo is the whole point of this feature, so assert it. Spec inconsistency: Appendix I lists table 014's length as `n2` (p.559), but DE112 is fixed at 3 digits (p.425); the test data follows DE112. |

## TC-008857 – Card Acceptor Terminal Identifier Information → approved

| | |
|---|---|
| **Triggering event** | Cardholder inserts the card at a **specific POS entry point (lane/register)** → the terminal identifies that entry point in table 018. |
| **Why the terminal sends it** | Table 018 *"Indicates the Point-of-Sale (POS) entry point. If the Merchant's Terminal Identifier supports a single POS entry point, this field contains the Terminal Identifier's Device Number. If the Merchant's Terminal Identifier supports multiple POS entry points, the host/controller/device assigns a terminal number to each POS entry point …"* Numeric, up to 4 digits. Required for multi-controller TransArmor–VeriFone Edition (TA-VE) transactions (p.562). |
| **Expected host response** | Approved. No echo is defined for this table. |
| **Test data check** | Table 018 = `5488`, length `004`. The format is correct, but the value is random. Terminal ID `JX41894821001` = device type `JX` + state `41` + merchant `894821` + **device number `001`** (p.417–418). For a single-lane terminal the value should be `001`; `5488` is only right if Merchant 01 is a multi-lane controller that assigned lane 5488. |
| **Notes** | Ask the client whether Merchant 01 has one POS entry point or several. If one, use the device number `001`. |

## TC-008858 – Point-of-Service Terminal Capability Codes → approved

| | |
|---|---|
| **Triggering event** | Nothing specific to this test case – it is the same as the plain purchase. Table 031 is sent on **every** transaction. |
| **Why the terminal sends it** | *"Terminal Capability values must be populated for all transactions, which include EMV, Magstripe, and Key Entered transactions from all POS devices … Once certified, the respective terminal capability values do not change regardless of the POS Entry Mode."* `12` = hybrid chip reader, contact and contactless (p.569). |
| **Expected host response** | Approved. |
| **Test data check** | Identical to TC-008853 except the sequence number; table 031 = `12` is in both. |
| **Notes** | This test case duplicates TC-008853. To make it meaningful, test a different certified terminal profile (e.g. `05`, contact-only chip reader), and check that table 031 stays the same across entry modes on one terminal. |

## TC-008859 – Fraud Enhanced Data → approved

| | |
|---|---|
| **Triggering event** | A cardholder who has a **registered customer profile with the merchant** inserts the card → the terminal adds the date that profile was last changed (table 039) as fraud-screening data. |
| **Why the terminal sends it** | Table 039: *"Last registered user profile change date. It must be in DDMMCCYY format."* Fixed length 8 (p.582–583). |
| **Expected host response** | Approved, as long as the date is valid. |
| **Test data check** | Table 039 = `98931626`, length `008`. The length is correct, but the value is not a date: day `98`, month `93`. Use a real past date, e.g. `15112026` (15 Nov 2026). |
| **Notes** | With the current value the host may reject or ignore the table, so the "approved" assertion isn't reliable. Precondition: the merchant keeps registered customer profiles (e.g. a customer or loyalty account). |

---

## Applies to all five test cases

- **Missing Inputs** lists "AVS-mismatch test card/address". It doesn't apply: AVS is for manually keyed credit sales (Appendix E code 127, p.519).
- **Terminal Identifier** `JX41894821001` is a generated value. Merchant 01's real registered terminal ID is needed; it also sets the device number for table 018.
- **Expected results** check only DE83 = 0. Also assert DE7 = `03`, DE6 = `1500`, DE5 present, DE86 echoed, and the S131 checksum echo (plus the table 011 echo for TC-008856).
