# Rule book review - ATL105 2026-5 request-level rules

Every rule with its verbatim 2026-5 quotes (✅ = machine-verified on the cited PDF page), exact check semantics (including the Segment Length formulas), fixed report wording and open questions. Quarantined rules do not run.

| Rule | Family | Type | Severity | Status | Programs | Headline |
|---|---|---|---|---|---|---|
| [REQ-CIT-001](#req-cit-001) | CIT | Test design defect | Low | proposed | * | ATL105 quote not found on the cited 2026-5 page |
| [REQ-DSN-001](#req-dsn-001) | DSN | Test design defect | High | proposed | * | Sent Transaction Type differs from the step's declared transaction type |
| [REQ-DSN-002](#req-dsn-002) | DSN | Test design defect | Low | proposed | * | Step message label does not match the transaction actually sent |
| [REQ-DSN-003](#req-dsn-003) | DSN | Test design defect | High | proposed | * | Sent POS Entry Mode differs from the step's declared entry mode |
| [REQ-DSN-004](#req-dsn-004) | DSN | Test design defect | Low | quarantined | * | Test case negative flags contradict each other |
| [REQ-DSN-005](#req-dsn-005) | DSN | Test design defect | High | proposed | * | Negative test does not actually break the constraint it targets |
| [REQ-EMV-001](#req-emv-001) | EMV | Test data defect | High | proposed | * | Segment 130 Segment Length must equal the segment's computed length |
| [REQ-EMV-002](#req-emv-002) | EMV | Test data defect | Medium | proposed | * | Segment 130 Segment Length must be four digits, at most 3043 |
| [REQ-EMV-003](#req-emv-003) | EMV | Test data defect | High | proposed | * | EMV Chip Data Length must equal the byte length of EMV Chip Data |
| [REQ-EMV-004](#req-emv-004) | EMV | Test data defect | High | proposed | * | EMV Chip Data must be present binary data of at most 999 bytes |
| [REQ-EMV-005](#req-emv-005) | EMV | Test data defect | High | proposed | * | EMV Chip Data must start with a correct BCD table length |
| [REQ-EMV-006](#req-emv-006) | EMV | Test data defect | High | proposed | * | EMV Chip Data must be well-formed Tag/Length/Value data |
| [REQ-EMV-007](#req-emv-007) | EMV | Test data defect | Medium | proposed | * | EMV Chip Data must not contain tag 5A (PAN) or tag 57 |
| [REQ-EMV-008](#req-emv-008) | EMV | Test data defect | High | proposed | * | EMV Chip Data must include tag 9F06 (AID) or tag 84 |
| [REQ-EMV-009](#req-emv-009) | EMV | Test data defect | Medium | proposed | * | EMV Card Sequence Number must be 000-099 or three spaces |
| [REQ-EMV-010](#req-emv-010) | EMV | Test data defect | Medium | proposed | * | EMV Card Sequence Number must match tag 5F34, or be three spaces |
| [REQ-EMV-011](#req-emv-011) | EMV | Test data defect | Medium | proposed | * | EMV Additional Information must use indicator 001 with EMVYES or EMVNOT |
| [REQ-EMV-012](#req-emv-012) | EMV | Test data defect | High | proposed | * | EMV Additional Information Length must equal the information's length |
| [REQ-EMV-013](#req-emv-013) | EMV | Test data defect | Medium | proposed | * | CA Public Key File Checksum must be 25 numeric digits when sent |
| [REQ-EMV-014](#req-emv-014) | EMV | Test data defect | Medium | quarantined | * | CA Public Key File Checksum must be populated in every EMV request |
| [REQ-EMV-015](#req-emv-015) | EMV | Test data defect | High | proposed | * | EMV Financial Transaction Request must contain Segment 130 |
| [REQ-EMV-016](#req-emv-016) | EMV | Test data defect | High | proposed | * | Segment 130 must not be sent in a Financial Transaction Request |
| [REQ-EMV-017](#req-emv-017) | EMV | Test data defect | High | proposed | * | Initial chip-read request must be an EMV request with Segment 130 |
| [REQ-EMV-018](#req-emv-018) | EMV | Test data defect | High | proposed | * | Segment 130 must not be sent with a fallback or swipe entry mode |
| [REQ-EMV-019](#req-emv-019) | EMV | Test data defect | Medium | proposed | * | EMV Chip Data must carry each data element once |
| [REQ-FLD-001](#req-fld-001) | FLD | Test data defect | High | proposed | * | Sequence Number is not six digits |
| [REQ-FLD-002](#req-fld-002) | FLD | Test data defect | High | proposed | * | Prompt Code is not a 1-character Transaction Type plus a 3-character Card Type |
| [REQ-FLD-008](#req-fld-008) | FLD | Test data defect | Medium | proposed | CREDIT | Full card discretionary data sent on a credit follow-up transaction |
| [REQ-FLD-009](#req-fld-009) | FLD | Test data defect | Medium | proposed | * | Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format |
| [REQ-FLD-010](#req-fld-010) | FLD | Test data defect | High | proposed | * | Moneris Data holds only a table ID instead of <tag><len><data> |
| [REQ-FLD-011](#req-fld-011) | FLD | Test data defect | High | proposed | * | WIC Discount Amount does not follow Account Type 97 / Amount Type 52 / currency / amount |
| [REQ-FLD-012](#req-fld-012) | FLD | Test data defect | High | proposed | * | WIC Product Data is not a Total Length followed by WIC subelements |
| [REQ-FLD-013](#req-fld-013) | FLD | Test data defect | High | proposed | * | Track 2 data is longer than 37 characters |
| [REQ-LIF-001](#req-lif-001) | LIF | Test data defect | High | proposed | * | Follow-up does not reuse the original transaction's Sequence Number |
| [REQ-LIF-002](#req-lif-002) | LIF | Test data defect | Medium | quarantined | * | New transaction reuses a Sequence Number already used in the test case |
| [REQ-LIF-003](#req-lif-003) | LIF | Test data defect | High | proposed | * | Follow-up that must reference the original approval has no Approval Number |
| [REQ-LIF-004](#req-lif-004) | LIF | Test data defect | High | quarantined | * | New purchase request carries an Approval Number, so it is not authorized online |
| [REQ-LIF-005](#req-lif-005) | LIF | Test data defect | High | proposed | * | Time-out reversal is not sent from the original transaction's device |
| [REQ-LIF-006](#req-lif-006) | LIF | Test data defect | Medium | quarantined | CREDIT | Follow-up sends full card discretionary data instead of only the expiration date |
| [REQ-LIF-007](#req-lif-007) | LIF | Test data defect | Medium | proposed | CREDIT | Follow-up expiration date is not in YYMM storage format |
| [REQ-LIF-008](#req-lif-008) | LIF | Test data defect | Medium | proposed | CREDIT,DEBIT | Follow-up POS entry mode does not persist from the original transaction |
| [REQ-LIF-009](#req-lif-009) | LIF | Test data defect | High | proposed | * | Reversal or time-out reversal amount differs from the original requested amount |
| [REQ-LIF-010](#req-lif-010) | LIF | Test design defect | High | quarantined | * | Time-out reversal after a partial approval uses the approved amount |
| [REQ-LIF-011](#req-lif-011) | LIF | Test design defect | High | proposed | * | Time-out reversal reverses a transaction type that does not allow one |
| [REQ-LIF-012](#req-lif-012) | LIF | Test design defect | Medium | proposed | * | Time-out reversal attempted more than three times |
| [REQ-LIF-013](#req-lif-013) | LIF | Test design defect | High | proposed | * | Follow-up references an original transaction of the wrong type |
| [REQ-LIF-014](#req-lif-014) | LIF | Test data defect | High | proposed | * | Prompt Code Transaction Type does not match the step's role |
| [REQ-LIF-015](#req-lif-015) | LIF | Test data defect | Medium | proposed | * | Local Date and Local Time sent on a transaction that does not carry it |
| [REQ-LIF-016](#req-lif-016) | LIF | Test data defect | Low | proposed | * | Time-out reversal does not carry the terminal local date and time |
| [REQ-LIF-017](#req-lif-017) | LIF | Test data defect | Medium | proposed | * | Retried follow-up uses different card credentials than the first attempt |
| [REQ-LIF-018](#req-lif-018) | LIF | Test design defect | High | proposed | CREDIT | Partial-approval flow built on a transaction that does not support partial approval |
| [REQ-LIF-019](#req-lif-019) | LIF | Test data defect | Medium | proposed | DEBIT | Debit void or completion sends full card discretionary (track) data |
| [REQ-MSG-001](#req-msg-001) | MSG | Test data defect | High | proposed | * | Number of Segments does not match the segments in the message |
| [REQ-MSG-006](#req-msg-006) | MSG | Test data defect | High | quarantined | * | Segment Length has the wrong number of digits |
| [REQ-MSG-007](#req-msg-007) | MSG | Test data defect | High | proposed | * | Standard Message Data Segment length does not match its fields and separators |
| [REQ-MSG-008](#req-msg-008) | MSG | Test data defect | High | proposed | * | NFC Payment Tokenization Data Segment is sent without its Segment Type 123 |
| [REQ-MSG-009](#req-msg-009) | MSG | Test data defect | High | proposed | * | Loyalty Card Data Segment is sent without its Segment Type 108 |
| [REQ-PRD-001](#req-prd-001) | PRD | Test data defect | High | proposed | * | Product Code Data Segment length does not match its content |
| [REQ-PRD-002](#req-prd-002) | PRD | Test data defect | High | proposed | * | Number of Products does not match the product entries sent |
| [REQ-PRD-003](#req-prd-003) | PRD | Test data defect | Medium | proposed | * | Service Level or Unit of Measure is not a defined code |
| [REQ-PRD-004](#req-prd-004) | PRD | Test data defect | Medium | proposed | * | Product Code is not a valid three-digit Appendix F code |
| [REQ-PRD-005](#req-prd-005) | PRD | Test data defect | Medium | proposed | * | Quantity does not follow the implied-decimal format |
| [REQ-PRD-006](#req-prd-006) | PRD | Test data defect | Medium | proposed | * | Unit Price does not follow the implied-decimal format |
| [REQ-PRD-007](#req-prd-007) | PRD | Test data defect | Medium | proposed | * | Product Amount is not a valid amount |
| [REQ-PRD-008](#req-prd-008) | PRD | Test data defect | High | proposed | * | Product amounts do not add up to the Standard Message amounts |
| [REQ-PRD-009](#req-prd-009) | PRD | Test data defect | Medium | proposed | * | Fuel product amounts do not add up to the Fuel Purchase Amount |
| [REQ-PRD-010](#req-prd-010) | PRD | Test data defect | Medium | proposed | * | Fuel products are not the first products in the segment |
| [REQ-PRD-011](#req-prd-011) | PRD | Test data defect | High | proposed | * | Product Code and Adjusted Product Code segments sent together |
| [REQ-PRG-001](#req-prg-001) | PRG | Test design defect | High | proposed | CREDIT | Prompt Code Card Type does not match the card program |
| [REQ-PRG-002](#req-prg-002) | PRG | Test design defect | High | proposed | CREDIT | Transaction type not supported for credit card processing |
| [REQ-PRG-003](#req-prg-003) | PRG | Test design defect | High | proposed | CREDIT | Customer-activated flow uses a transaction type not supported for CAT credit |
| [REQ-PRG-004](#req-prg-004) | PRG | Test design defect | High | proposed | * | EMV request sent for a transaction type not supported for EMV |
| [REQ-PRG-005](#req-prg-005) | PRG | Test design defect | High | quarantined | CREDIT | Cash back amount sent on a Visa or MasterCard credit transaction |
| [REQ-PRG-006](#req-prg-006) | PRG | Test data defect | Medium | proposed | * | Fuel or nonfuel amount longer than 7 digits for a non-Amex card |
| [REQ-PRG-007](#req-prg-007) | PRG | Test design defect | High | proposed | DEBIT | Transaction type not supported for debit card processing |
| [REQ-PRG-008](#req-prg-008) | PRG | Test design defect | High | proposed | DEBIT | Time-out reversal of a debit completion |
| [REQ-PRG-009](#req-prg-009) | PRG | Test design defect | High | proposed | EBT | Transaction type not supported for EBT processing |
| [REQ-PRG-010](#req-prg-010) | PRG | Test design defect | High | proposed | PINLESS_DEBIT | Transaction type not supported for PINless POS Debit card processing |
| [REQ-PRG-011](#req-prg-011) | PRG | Test design defect | High | proposed | PINLESS_DEBIT | PINless POS Debit test case requests cash back |
| [REQ-PRG-012](#req-prg-012) | PRG | Test design defect | High | proposed | SIGNATURE_DEBIT | Transaction type not supported for Signature Debit card processing |
| [REQ-PRG-013](#req-prg-013) | PRG | Test design defect | High | proposed | SIGNATURE_DEBIT | Signature Debit test case requests cash back |
| [REQ-PRG-014](#req-prg-014) | PRG | Test design defect | High | proposed | STORED_VALUE | Transaction type not supported for stored value card processing |
| [REQ-PRG-015](#req-prg-015) | PRG | Test design defect | High | proposed | CHECK | Transaction type not supported for check processing (Purchase only) |
| [REQ-PRG-016](#req-prg-016) | PRG | Test design defect | Medium | proposed | * | Loyalty card information sent on a transaction type that cannot carry it |
| [REQ-PRS-002](#req-prs-002) | PRS | Test data defect | High | proposed | * | Approval Number sent on an original purchase request |
| [REQ-PRS-003](#req-prs-003) | PRS | Test data defect | Medium | quarantined | * | Local Date and Local Time sent on a transaction that is not a capture |
| [REQ-PRS-004](#req-prs-004) | PRS | Test data defect | High | proposed | * | Cash back amount sent on a Visa or MasterCard credit transaction |
| [REQ-PRS-005](#req-prs-005) | PRS | Test data defect | Medium | quarantined | * | Fuel purchase amount sent on a non-fuel transaction |
| [REQ-PRS-006](#req-prs-006) | PRS | Test data defect | Medium | proposed | * | Token PAN Suffix is sent in the request although the authorizer returns it |
| [REQ-PRS-007](#req-prs-007) | PRS | Test data defect | High | proposed | * | Loyalty Program ID missing from the Loyalty Card Data Segment |
| [REQ-PRS-008](#req-prs-008) | PRS | Test data defect | Medium | proposed | * | Loyalty Expiration Date is populated although it is reserved for future use |
| [REQ-PRS-009](#req-prs-009) | PRS | Test data defect | High | proposed | * | Check Account Number does not carry the check's MICR data |
| [REQ-PRS-010](#req-prs-010) | PRS | Test data defect | Medium | proposed | * | Manually keyed check is sent without its Check Number |
| [REQ-PRS-011](#req-prs-011) | PRS | Test data defect | Medium | proposed | * | Manually entered check lacks the driver's license data its check processor requires |
| [REQ-PRS-012](#req-prs-012) | PRS | Test data defect | High | proposed | * | ECA/TeleCheck void request is sent without the original Trace ID |
| [REQ-PRS-013](#req-prs-013) | PRS | Test data defect | Medium | proposed | FLEET | Fleet card request is sent without the Fleet Data Segment |
| [REQ-TOT-001](#req-tot-001) | TOT | Test data defect | High | proposed | * | Totals Data Segment length does not match its content |
| [REQ-TOT-002](#req-tot-002) | TOT | Test data defect | High | proposed | * | Totals Request does not carry exactly the Totals Data Segment |
| [REQ-TOT-003](#req-tot-003) | TOT | Test data defect | High | proposed | * | Totals Prompt Code is not the fixed value |
| [REQ-TOT-004](#req-tot-004) | TOT | Test data defect | Medium | proposed | * | Totals Information Byte is not single- or multimessage |
| [REQ-TOT-005](#req-tot-005) | TOT | Test data defect | Medium | proposed | * | Hardware, software or firmware version missing or wrong length |
| [REQ-TOT-006](#req-tot-006) | TOT | Test data defect | High | proposed | * | Totals Date is not a valid totals code or date |
| [REQ-TOT-007](#req-tot-007) | TOT | Test data defect | High | proposed | * | Totals amount or count field has the wrong fixed format |
| [REQ-TOT-008](#req-tot-008) | TOT | Test data defect | High | proposed | * | Card Label is not a listed code of four characters |
| [REQ-TOT-009](#req-tot-009) | TOT | Test data defect | Medium | proposed | * | Totals Currency Code is not a valid Appendix L code |
| [REQ-TOT-010](#req-tot-010) | TOT | Test data defect | High | proposed | * | Totals Request is sent without the merchant password |
| [REQ-TOT-011](#req-tot-011) | TOT | Test data defect | Medium | proposed | * | Employee Number is not four digits |
| [REQ-TOT-012](#req-tot-012) | TOT | Test data defect | Medium | proposed | * | Category totals repeated or out of the documented order |
| [REQ-TOT-013](#req-tot-013) | TOT | Test data defect | Medium | proposed | * | Grand Total does not equal the category totals it includes |
| [REQ-TOT-014](#req-tot-014) | TOT | Test data defect | High | proposed | * | Totals Terminal Identifier or Sequence Number missing or malformed |
| [REQ-VI-001](#req-vi-001) | VI | Test data defect | High | proposed | * | Segment 111 Segment Length does not match the segment's actual content |
| [REQ-VI-002](#req-vi-002) | VI | Test data defect | High | proposed | * | Variable Information Length is not the 3-digit length of its Variable Information |
| [REQ-VI-003](#req-vi-003) | VI | Test data defect | High | proposed | * | Variable Information Indicator is empty or not a valid Appendix I table id |
| [REQ-VI-004](#req-vi-004) | VI | Test data defect | High | proposed | * | Variable Information of a table repetition is empty |
| [REQ-VI-005](#req-vi-005) | VI | Test data defect | High | proposed | * | Segment 111 or one of its tables exceeds the 2026-5 maximum length |
| [REQ-VI-006](#req-vi-006) | VI | Test data defect | Medium | quarantined | * | Same Variable Information table id appears more than once in Segment 111 |
| [REQ-VI-007](#req-vi-007) | VI | Test data defect | Medium | proposed | * | POS Entry Mode (Table 005) or Terminal Capability (Table 031) missing from a financial request |
| [REQ-VI-008](#req-vi-008) | VI | Test data defect | Medium | proposed | * | POS Condition Code (Table 030) missing on an EMV or credential-on-file request |
| [REQ-VI-009](#req-vi-009) | VI | Test data defect | Medium | proposed | * | Subsequent credential-on-file request lacks the Transaction Initiation Indicator (Table 049 sub-table 02) |
| [REQ-VI-010](#req-vi-010) | VI | Test data defect | Medium | proposed | * | Subsequent credential-on-file request does not use POS Entry Mode 10 in Table 005 |
| [REQ-VI-011](#req-vi-011) | VI | Test data defect | Medium | proposed | * | MasterCard credential-on-file request lacks or mis-sets the MIT/CIT category (Table 056 sub-table 09) |
| [REQ-VI-012](#req-vi-012) | VI | Test data defect | Medium | proposed | * | Recurring or installment credential-on-file request has indicators that contradict its initiator |
| [REQ-VI-020](#req-vi-020) | VI | Test data defect | Medium | proposed | * | AVS data (Table 003) is not ZIP or ZIP+4 followed by street address |
| [REQ-VI-021](#req-vi-021) | VI | Test data defect | Medium | proposed | * | Card verification data (Table 004) has the wrong length for the card brand |
| [REQ-VI-022](#req-vi-022) | VI | Test data defect | High | proposed | * | POS Entry Mode (Table 005) is not a valid 3-digit Appendix J code |
| [REQ-VI-023](#req-vi-023) | VI | Test data defect | Medium | proposed | * | Currency Code (Table 006) is not a 3-digit numeric code |
| [REQ-VI-024](#req-vi-024) | VI | Test data defect | Medium | proposed | * | SIC (Table 007) is not 4 to 6 digits |
| [REQ-VI-025](#req-vi-025) | VI | Test data defect | Medium | proposed | * | Partial Approval Indicator (Table 009) is not 0, 1 or 5 |
| [REQ-VI-026](#req-vi-026) | VI | Test data defect | Medium | proposed | * | Special Payments Indicator (Table 013) is not R or I |
| [REQ-VI-027](#req-vi-027) | VI | Test data defect | Medium | proposed | * | Suspected Fraud Reversal indicator (Table 017) is not the fixed value 34 |
| [REQ-VI-028](#req-vi-028) | VI | Test data defect | Medium | proposed | * | Card Acceptor Terminal Identifier (Table 018) is not 1 to 4 digits |
| [REQ-VI-029](#req-vi-029) | VI | Test data defect | Medium | proposed | * | Customer Name (Table 027) is empty or longer than 50 characters |
| [REQ-VI-030](#req-vi-030) | VI | Test data defect | Medium | proposed | * | Universal Unique Identifier (Table 029) is empty or longer than 41 characters |
| [REQ-VI-031](#req-vi-031) | VI | Test data defect | Medium | proposed | * | POS Condition Code (Table 030) is not 10 digits with a valid terminal type |
| [REQ-VI-032](#req-vi-032) | VI | Test data defect | Medium | proposed | * | Terminal Capability Code (Table 031) is not a valid 2-digit code |
| [REQ-VI-033](#req-vi-033) | VI | Test data defect | Medium | proposed | * | POS Additional Data (Table 032) sub-tables are malformed or use undefined values |
| [REQ-VI-034](#req-vi-034) | VI | Test data defect | Medium | proposed | * | Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date |
| [REQ-VI-035](#req-vi-035) | VI | Test data defect | Medium | proposed | * | Final Amount Indicator (Table 040) is not the value 1 |
| [REQ-VI-036](#req-vi-036) | VI | Test data defect | Medium | proposed | * | Country Subdivision (Table 041) is empty or longer than 3 characters |
| [REQ-VI-037](#req-vi-037) | VI | Test data defect | Medium | proposed | * | Cardholder Language (Table 042) is not a 3-character ISO 639-2 code |
| [REQ-VI-038](#req-vi-038) | VI | Test data defect | Medium | proposed | * | Merchant Supplementary Data (Table 049) sub-tables are malformed or hold undefined values |
| [REQ-VI-039](#req-vi-039) | VI | Test data defect | Medium | proposed | * | Stored Credentials Additional Data (Table 056) sub-tables are malformed or hold undefined values |
| [REQ-VI-040](#req-vi-040) | VI | Test data defect | Medium | proposed | * | Real Time Account Updater data (Table 060) sub-tables are malformed or undefined |
| [REQ-VI-041](#req-vi-041) | VI | Test data defect | Medium | proposed | * | Transaction Link Identifier (Table 072) is empty or longer than 22 characters |
| [REQ-VI-042](#req-vi-042) | VI | Test data defect | Medium | proposed | * | Future Transaction Amount (Table 073) is not exactly 12 digits |
| [REQ-VI-050](#req-vi-050) | VI | Test data defect | Medium | proposed | * | Suspected Fraud Reversal indicator (Table 017) sent outside a purchase reversal request |
| [REQ-VI-051](#req-vi-051) | VI | Test data defect | Medium | proposed | * | Final Amount Indicator (Table 040) sent outside an EMV initial transaction |
| [REQ-VI-052](#req-vi-052) | VI | Test data defect | Medium | proposed | * | Real Time Account Updater data (Table 060) used where 2026-5 does not allow it |
| [REQ-VI-053](#req-vi-053) | VI | Test data defect | Medium | proposed | * | Recurring indicator R (Table 013) sent for a non-credit or ineligible card brand |
| [REQ-VI-054](#req-vi-054) | VI | Test data defect | Medium | proposed | * | Universal Unique Identifier (Table 029) sent on a transaction that never received one |
| [REQ-VI-055](#req-vi-055) | VI | Test data defect | Medium | proposed | DEBIT | POS Entry Mode 10 (credential on file) sent on a debit transaction |
| [REQ-VI-056](#req-vi-056) | VI | Test data defect | High | proposed | * | Visa Trusted Agent Program data (Table 010) is not the fixed 30 characters |
| [REQ-VI-057](#req-vi-057) | VI | Test data defect | Medium | proposed | * | Partial Approval Indicator in Table 009 contradicts Element 121 |

<a id="req-cit-001"></a>
## REQ-CIT-001 - ATL105 quote not found on the cited 2026-5 page

- **Family / type / severity / scope / status:** CIT · Test design defect · Low · `tc` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `tc_quotes_verbatim` - Quotes in spec_basis[], citation_notes[] (source_id null or ATL105) and fact_tickets[] (all rule_ids ATL105) are split on ellipses; every fragment must verify (exact/nosup/loose) on the cited PDF page, allowing continuation to the next page or a start on the previous page. Failing quotes found elsewhere -> wrong-page; not found anywhere -> not-in-2026-5 unless the item declares verbatim=false. layout_summary items are skipped. pattern = failure type + quote hash.
- **Rule:** A quote a test case attributes to ATL105 must appear verbatim on the cited 2026-5 page.
- **Why:** Traceability requires every quoted requirement to be the exact 2026-5 text at the cited page.
- **Effect:** Reviewers cannot confirm the requirement behind the test; a wrong page or reworded text may hide a changed requirement.
- **Fix:** Replace the quote with the exact 2026-5 text or correct the cited page.
- **Quotes:**
  - ✅ 13. Data Element Descriptions, PDF p.341 (13-1), match `exact`: "This chapter describes each data element in the messages described in chapter 11"

<a id="req-dsn-001"></a>
## REQ-DSN-001 - Sent Transaction Type differs from the step's declared transaction type

- **Family / type / severity / scope / status:** DSN · Test design defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `leg_code_vs_prompt_code` - For each step: if the leg declares a transaction type code, the Transaction Type inside the sent Prompt Code (segment 100/105) must equal it; if the leg declares only a prompt_code (totals), the sent Prompt Code string must equal it. Steps without a leg or with a non-object Prompt Code are skipped.
- **Rule:** The Transaction Type code inside the Prompt Code sent by a step must be the transaction type code the test case declares for that step.
- **Why:** 2026-5 defines the Prompt Code as the Transaction Type (one character) plus the Card Type; the Transaction Type decides which transaction the host processes.
- **Effect:** The request exercises a different transaction from the one the test case claims to test.
- **Fix:** Align the step's declared transaction type code and the Prompt Code Transaction Type in the test data file.
- **Quotes:**
  - ✅ 13.2 Element 78 Prompt Code, PDF p.400 (13-60), match `exact`: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."

<a id="req-dsn-002"></a>
## REQ-DSN-002 - Step message label does not match the transaction actually sent

- **Family / type / severity / scope / status:** DSN · Test design defect · Low · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `leg_message_vs_td` - If the leg message is a request message name it must equal the test data message name. If it is an Appendix G transaction type name, the sent message must be a financial request and the sent Transaction Type must be one of the codes that carry that name in Appendix G.
- **Rule:** A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.
- **Why:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.
- **Effect:** Readers and reports describe the step as a different transaction from the one sent.
- **Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.
- **Quotes:**
  - ✅ Appendix G Valid Transaction Type Codes, PDF p.545 (G-1), match `exact`: "The Transaction Type code (one character) identifies the type of transaction being processed."

<a id="req-dsn-003"></a>
## REQ-DSN-003 - Sent POS Entry Mode differs from the step's declared entry mode

- **Family / type / severity / scope / status:** DSN · Test design defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"]}`
- **Check:** `leg_entry_code_vs_table_005` - For each step whose leg declares an entry_code and whose test data carries Table 005 in segment 111: the first len(entry_code) characters of Table 005 data must equal the entry_code. Absence of Table 005 is left to the Variable Information rules.
- **Rule:** The PAN entry mode carried in Table 005 positions 1-2 must be the entry mode the test case declares for the step.
- **Why:** 2026-5 carries the Point-of-Service Entry Mode in Table 005; positions 1-2 are the PAN Entry Mode code that tells the host how the card was read.
- **Effect:** The request exercises a different card-entry path from the one the test case claims.
- **Fix:** Align the step's declared entry code with Table 005 positions 1-2 in the test data file.
- **Quotes:**
  - ✅ Appendix J, PDF p.638 (J-1), match `exact`: "A valid 3-digit Point-of-Service Entry Mode code has the following components:"
  - ✅ Appendix I Table 005, PDF p.555 (I-6), match `exact`: "The POS Entry Mode field must be populated for all transactions"

<a id="req-dsn-004"></a>
## REQ-DSN-004 - Test case negative flags contradict each other

- **Family / type / severity / scope / status:** DSN · Test design defect · Low · `tc` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `polarity_consistency` - polarity Negative <=> negative_class set; when is_negative is a boolean it must equal (polarity == Negative).
- **Rule:** A test case's polarity, negative class and is_negative flag must describe the same test intent.
- **Why:** The flags decide whether the request is meant to be valid under 2026-5; contradictory flags leave the intent undefined.
- **Effect:** Tools and readers can treat a negative test as positive or the reverse.
- **Fix:** Set is_negative, polarity and negative_class consistently.
- **Quotes:**
  - ✅ Appendix G code S, PDF p.546 (G-2), match `exact`: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction."
- **Open question:** No 2026-5 text governs test-case polarity flags; approve as an internal-consistency rule or drop it.

<a id="req-dsn-005"></a>
## REQ-DSN-005 - Negative test does not actually break the constraint it targets

- **Family / type / severity / scope / status:** DSN · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `negative_target_really_violated` - For each request element with method deliberate_violation_*: _length -> sent value length > 2026-5 Maximum Length of the element (Chapter 13 header; non-TransArmor request length where several are given); _empty -> field present and ""; _charset -> value contains a character outside the 2026-5 Character Type (N digits, A letters/space, AN letters/digits/space, ANS printable); _missing_mandatory -> field absent or ""; _missing_segment -> segment absent. Findings carry no segment/element so the negative-target guard does not hide them.
- **Rule:** The value a negative test sends for its declared target must really break the declared 2026-5 constraint (length, empty, character type, missing field or missing segment).
- **Why:** 2026-5 Chapter 13 fixes each element's character type and maximum length; a negative test only tests that limit if the sent value is outside it.
- **Effect:** The negative test sends a valid request and cannot prove the host rejects the targeted violation.
- **Fix:** Change the target value in the test data so it breaks the declared 2026-5 limit, or correct the declared violation.
- **Quotes:**
  - ✅ 13.2 element information legend, PDF p.361 (13-21), match `exact`: "Maximum data length in bytes"
  - ✅ 12.1 Standard Message Data Segment, PDF p.223 (12-6), match `exact`: "When a field is not populated, still send the Field Separator."

<a id="req-emv-001"></a>
## REQ-EMV-001 - Segment 130 Segment Length must equal the segment's computed length

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "derived", "carried", "undeclared"]}`
- **Check:** `segment130_length_value` - Segment Length = 3 (Segment Type) + 4 (Segment Length) + len(CA Public Key File Checksum) + len(EMV Card Sequence Number) + len(EMV Chip Data Length) + bytes(EMV Chip Data) + sum over EMV Additional Information repetitions of [len(Indicator) + len(Length) + len(Information)] + 7 Field Separators. Absent fields count 0 (their separators are still sent). EMV Chip Data is counted in bytes = number of hex characters / 2; the rule is skipped when EMV Chip Data is not an even-length hex string (REQ-EMV-004) or Segment Length is not numeric (REQ-EMV-002). Finding when int(Segment Length) != computed value; corrected = computed value as 4 digits. Pattern names the alternative the actual value matches (chip data counted as hex characters, final separator not counted, separators not counted) or the delta.
- **Rule:** The EMV Request Data Segment length equals Segment Type (3) + Segment Length (4) + the lengths of fields 3-6 with EMV Chip Data counted in bytes + every EMV Additional Information repetition + 7 Field Separators.
- **Why:** 2026-5 computes Segment Length from the lengths of all elements in the segment plus their Field Separators. Segment 130 has a separator after each of fields 1-6 and one after the final EMV Additional Information Section, and EMV Chip Data is binary.
- **Effect:** A wrong Segment Length makes the host mis-frame Segment 130 and anything after it, so the EMV request is rejected as malformed instead of exercising the intended scenario.
- **Fix:** Recompute Segment Length from the values actually present, counting EMV Chip Data as hex characters divided by two, add 7 separators, and write the result as four digits.
- **Quotes:**
  - ✅ 13.2 Element 84 Segment Length, PDF p.406 (13-66), match `exact`: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements."
  - ✅ 12.20 EMV Request Data Segment, PDF p.270 (12-53), match `exact`: "Note: There is a Field Separator between Field Nos.1 and 2, Field Nos. 2 and 3, Field Nos. 3 and 4, Field Nos. 4 and 5, Field Nos. 5 and 6 and between Field No. 6 and EMV Additional Information Section. Even when a field is not populated, you still need to send the Field Separator. Field Separators are not present between the elements in EMV Additional Information Section. Field Separators are not present between repetitions of EMV Additional Information Section. A Field Separator follows the final EMV Additional Information Section."
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format."
- **Open question:** Counting convention (pilot match rate over all 190 Segment-130 files): F1 EMV Chip Data in bytes + 7 FS (adopted) 190/190; F2 bytes + 6 FS (final separator after the EMV Additional Information Section not counted) 0/190; F3 hex characters + 7 FS 0/190; F4 hex characters + 6 FS 0/190; F5 bytes, no FS 0/190; F6 declared EMV Chip Data Length (294) + 7 FS 0/190; F7 F1 without the Segment Length element itself 0/190. F1 also reproduces the 2026-5 maximum: 3+4+25+3+3+999 + 6 FS + 2,000 (section incl. its final FS) = 3043. Please confirm F1.

<a id="req-emv-002"></a>
## REQ-EMV-002 - Segment 130 Segment Length must be four digits, at most 3043

- **Family / type / severity / scope / status:** EMV · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "derived", "carried", "undeclared"]}`
- **Check:** `segment130_length_format` - Segment 130 Segment Length must be present, exactly 4 numeric digits, and between 0001 and 3043. Patterns: absent, empty, non-numeric, zero, out-of-range>3043, width-N (corrected = value zero-padded to 4).
- **Rule:** In the EMV Request Data Segment, Segment Length is exactly four numeric digits and its value does not exceed 3043.
- **Why:** 2026-5 names the EMV Request Data Segment (No. 130) among the seven segments whose Segment Length has four digits, and limits the segment to 3043 characters.
- **Effect:** A three-digit, non-numeric or oversized Segment Length breaks the framing the host expects for Segment 130.
- **Fix:** Write Segment Length as four digits with leading zeros (for example 0204) and keep the segment within 3043 characters.
- **Quotes:**
  - ✅ 13.2 Element 84 Segment Length, PDF p.406 (13-66), match `exact`: "Segment Length has a length of four digits in the following seven instances only: • EBT Data Segment (No. 103) • SKU Data Segment (No. 114) • Print Data Segment (No. 115) • Proprietary Data Load Segment (No. 118) • Print Data 2 Segment (No. 120) • EMV Request Data Segment (No.130)"
  - ✅ 12.20 EMV Request Data Segment, PDF p.270 (12-53), match `exact`: "It has a maximum length of 3043 alphanumeric characters (001–3043/a-z/A–Z)."
  - ✅ 13.2 Element 84 Segment Length, PDF p.407 (13-67), match `exact`: "001-3043 EMV Request Data Segment (No.130)"
- **Open question:** The 11.8.1 Data Section No. 3 table (p.206) prints a maximum of 9999 for Segment 130, while 12.20 (p.270) and Element 84 (p.407) give 3043. The rule uses 3043 (two sources plus the field arithmetic); no pilot file comes near either limit (all 0204).

<a id="req-emv-003"></a>
## REQ-EMV-003 - EMV Chip Data Length must equal the byte length of EMV Chip Data

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "derived", "carried", "undeclared"]}`
- **Check:** `emv_chip_data_length_bytes` - When EMV Chip Data is a non-empty even-length hex string of at most 999 bytes, EMV Chip Data Length must equal f'{len(hex) // 2:03d}' (bytes of the whole field, including its 2-byte table length). Skipped when EMV Chip Data is a declared negative target. Patterns: counts-hex-characters (value = hex length), excludes-table-length (value = bytes - 2), format, mismatch, absent. corrected = expected.
- **Rule:** EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.
- **Why:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.
- **Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.
- **Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.
- **Quotes:**
  - ✅ 13.2 Element 189 EMV Chip Data Length, PDF p.477 (13-137), match `exact`: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response."
  - ✅ 13.2 Element 189 EMV Chip Data Length, PDF p.477 (13-137), match `exact`: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits"
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format."
- **Open question:** Unit of EMV Chip Data Length (pilot match rate over 190 files): A bytes of the whole field incl. the 2-byte table length = hex/2 (adopted) 0/190; B bytes of the TLV data only = table length value 0/190; C hex characters of the JSON rendering 190/190. Reading C contradicts Element 190 (binary, max 999 bytes, 000-999) and the same files' Segment Length (which matches only when the chip data counts 147 bytes), so every pilot file is internally inconsistent under any reading. Please confirm reading A.

<a id="req-emv-004"></a>
## REQ-EMV-004 - EMV Chip Data must be present binary data of at most 999 bytes

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_chip_data_present_binary` - EMV Chip Data must be present and non-empty, must be an even-length string of hex digits (the JSON rendering of the binary field) and must not exceed 999 bytes (hex length / 2). Patterns: absent, empty, odd-length, not-hex, over-999-bytes.
- **Rule:** EMV Chip Data is populated in Segment 130 and is a hex rendering of binary data (two hex characters per byte) of at most 999 bytes.
- **Why:** 2026-5 marks EMV Chip Data as required in all EMV transactions, gives it a maximum of 999 bytes and states that all fields after the table length are in binary format.
- **Effect:** Without decodable chip data the host has no EMV data to process, so the EMV request cannot exercise chip processing.
- **Fix:** Populate EMV Chip Data with hex-encoded binary chip data (table length plus TLV items) of at most 999 bytes.
- **Quotes:**
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "Processing Rules: Required in all EMV transactions. EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions."
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format."
  - ✅ 12.20 EMV Request Data Segment, PDF p.271 (12-54), match `exact`: "6 190 EMV Chip Data 999 R Identifies the EMV chip data."

<a id="req-emv-005"></a>
## REQ-EMV-005 - EMV Chip Data must start with a correct BCD table length

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_chip_data_table_length` - For hex-rendered EMV Chip Data: the first 2 bytes are the table length in packed BCD (4 decimal digits) and int(prefix) must equal the number of bytes that follow it (total bytes - 2). Patterns: too-short, table-length-not-bcd, table-length-equals-total (prefix counts itself), table-length-mismatch. corrected = chip data with the prefix replaced by the correct 4-digit BCD value.
- **Rule:** The first two bytes of EMV Chip Data are the table length in packed BCD (for example 0145) and equal the number of bytes of Tag/Length/Value data that follow them.
- **Why:** 2026-5 describes the chip data as a BCD-packed length (example 0nnn) followed by the Tag/Length/Value data, and states that all fields after the table length are binary.
- **Effect:** A wrong or non-BCD table length makes the host take the wrong amount of TLV data, so the chip data is rejected or misread.
- **Fix:** Set the first two bytes to the packed-BCD count of the TLV bytes that follow (hex characters after the first four, divided by two).
- **Quotes:**
  - ✅ Appendix R EMV Chip Data Example, PDF p.697 (R-1), match `exact`: "Length N3 Example: 0nnn Tag/length/value data ANSB …999 EMV chip tag fields included as applicable"
  - ✅ Appendix R EMV Chip Data Example, PDF p.697 (R-1), match `exact`: "01\06 EMV/Chip Data length (BCD packed)"
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "All fields after the table length are in binary format."
- **Open question:** 2026-5 does not say in words whether the table length counts itself. Pilot match rate: counts only the bytes after it (adopted; Appendix R lists Length before the Tag/length/value data) 190/190; counts the whole field 0/190. The Appendix R example itself is not consistent (prefix 0106, listed TLVs total 116 bytes).
- **Open question:** The framework helper jsonio.emv_tags assumes the adopted reading (prefix = bytes after it) but accepts tags longer than 2 bytes and has no 255-byte value cap; this family uses its own Element 190 parser instead.

<a id="req-emv-006"></a>
## REQ-EMV-006 - EMV Chip Data must be well-formed Tag/Length/Value data

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_chip_data_tlv_structure` - Parse the bytes after the 2-byte table length as TLV items per Element 190: tag = 1 byte, or 2 bytes when the low five bits of the first byte are all 1; length = 1 byte when bit 8 is 0, else bits 1-7 give the number of following length bytes (must be >= 1 and present); the value must fit inside the field; the last item must end exactly at the end of the field. Each value must be <= 255 bytes. Patterns: tag-truncated, length-missing, length-invalid, value-truncated, value-over-255.
- **Rule:** After the table length, EMV Chip Data is a sequence of complete TLV items: a 1- or 2-byte tag, a short- or long-form length and a value of at most 255 bytes, with the last item ending exactly at the end of the field.
- **Why:** 2026-5 specifies 1- or 2-byte tags, defines the short and long length forms, and limits the data of each Tag/Length/Value combination to 255 bytes.
- **Effect:** Truncated or over-long TLV items cannot be decoded by the host, so the EMV data is rejected or misread.
- **Fix:** Rebuild the TLV sequence so every tag, length and value is complete and no value exceeds 255 bytes, then update the table length and both length fields.
- **Quotes:**
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "Each sub element or Tag can be either one or two bytes long."
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "If the first bit of the first byte is a 1, the remaining bits (next seven) are a binary representation of the number of following bytes of the length field. If the first bit is 0, the remaining bits indicate the actual length of the data that follows."
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.479 (13-139), match `exact`: "The data of each Tag/Length/Value combination is up to 255 bytes long, depending on the length of the field specified by the preceding length portion of the sub element."

<a id="req-emv-007"></a>
## REQ-EMV-007 - EMV Chip Data must not contain tag 5A (PAN) or tag 57

- **Family / type / severity / scope / status:** EMV · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_chip_data_forbidden_tags` - Parse EMV Chip Data (REQ-EMV-006 parser, items read before any structural error). Finding when any item has tag 5A or 57. corrected = chip data without those items and with a recomputed table length (when the parse is complete).
- **Rule:** The TLV items in EMV Chip Data do not include tag 5A (Application PAN) or tag 57 (Track 2 equivalent data).
- **Why:** 2026-5 states that Tag 5A (PAN) and Tag 57 (Track 2 equivalent data) must not be included in Data Element 190, EMV Chip Data.
- **Effect:** The request carries card data in a field where 2026-5 forbids it, so it is not a compliant EMV request.
- **Fix:** Remove the 5A and 57 TLV items from EMV Chip Data and update the table length, EMV Chip Data Length and Segment Length.
- **Quotes:**
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "Note: Tag '5A' (PAN) and Tag '57' (Track 2 equivalent data) must not be included in Data Element 190 - EMV Chip Data."

<a id="req-emv-008"></a>
## REQ-EMV-008 - EMV Chip Data must include tag 9F06 (AID) or tag 84

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_chip_data_application_id` - Only when the TLV parse of EMV Chip Data is complete: finding when neither tag 9F06 nor tag 84 is present.
- **Rule:** The TLV items in EMV Chip Data include the Application Identifier (tag 9F06) or the Dedicated File Name (tag 84).
- **Why:** 2026-5 states that, for the EMV transaction to be processed properly, the AID TLV (tag 9F06) or the Dedicated File Name (tag 84) must be included in EMV Chip Data.
- **Effect:** Without an application identifier the host cannot process the EMV transaction properly, so the intended chip flow is not exercised.
- **Fix:** Add a 9F06 or 84 TLV item for the card application to EMV Chip Data and update the lengths.
- **Quotes:**
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)."

<a id="req-emv-009"></a>
## REQ-EMV-009 - EMV Card Sequence Number must be 000-099 or three spaces

- **Family / type / severity / scope / status:** EMV · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_card_sequence_format` - When EMV Card Sequence Number is populated and not three spaces it must be exactly 3 digits with value 000-099. Patterns: width-N (corrected = zero-padded), out-of-range, charset. Empty or absent values are judged by REQ-EMV-010.
- **Rule:** When populated, EMV Card Sequence Number is exactly three characters: digits 000 to 099, or three spaces.
- **Why:** 2026-5 defines EMV Card Sequence Number as a fixed three-byte field, right-aligned and zero-padded, with valid values 000-099, or three spaces when the card does not provide tag 5F34.
- **Effect:** A value outside this format is not a valid card sequence number and can be rejected or misread by the host.
- **Fix:** Write the card sequence number as three digits with leading zeros (for example 001), or three spaces when the card provides no tag 5F34.
- **Quotes:**
  - ✅ 13.2 Element 188 EMV Card Sequence Number, PDF p.477 (13-137), match `exact`: "Representation: Fixed length of three bytes, right-aligned and padded with zeroes Space-filled if EMV Tag 5F34 is not provided by the EMV chip card"
  - ✅ 13.2 Element 188 EMV Card Sequence Number, PDF p.477 (13-137), match `exact`: "Valid Codes/Values: 000—099 EMV Card Sequence Number is supplied by the EMV chip card Spaces Three spaces if EMV Tag 5F34 is not provided by the EMV chip card"

<a id="req-emv-010"></a>
## REQ-EMV-010 - EMV Card Sequence Number must match tag 5F34, or be three spaces

- **Family / type / severity / scope / status:** EMV · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_card_sequence_vs_5f34` - Only when the TLV parse of EMV Chip Data is complete and EMV Chip Data is not a declared negative target: if tag 5F34 is present and its value is decimal 00-99, EMV Card Sequence Number must equal f'{int(value):03d}'; if tag 5F34 is absent it must be three spaces. A repeated tag uses its last value. Patterns: differs-from-5F34, not-space-filled-without-5F34, empty, absent. corrected = expected.
- **Rule:** If EMV Chip Data contains tag 5F34, EMV Card Sequence Number equals its value as three digits; if tag 5F34 is absent, EMV Card Sequence Number is three spaces.
- **Why:** 2026-5 says the field carries the card sequence number supplied by the EMV chip card, is required when the card includes it in the EMV data, and is sent as three spaces when tag 5F34 is not provided.
- **Effect:** A card sequence number that disagrees with the chip data describes a different card, so the request is internally inconsistent.
- **Fix:** Copy the tag 5F34 value into EMV Card Sequence Number as three digits, or send three spaces when the chip data has no tag 5F34.
- **Quotes:**
  - ✅ 13.2 Element 188 EMV Card Sequence Number, PDF p.477 (13-137), match `exact`: "Identifies the card sequence number supplied by the EMV chip card."
  - ✅ 13.2 Element 188 EMV Card Sequence Number, PDF p.477 (13-137), match `exact`: "For transactions containing ICC Data, the Card Sequence Number is required when the card product includes the Card Sequence Number in the EMV data."
  - ✅ 13.2 Element 188 EMV Card Sequence Number, PDF p.477 (13-137), match `exact`: "Note: If EMV Tag 5F34 is not provided by the card, send three spaces"

<a id="req-emv-011"></a>
## REQ-EMV-011 - EMV Additional Information must use indicator 001 with EMVYES or EMVNOT

- **Family / type / severity / scope / status:** EMV · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_additional_information_values` - Segment 130 must carry at least one EMV Additional Information repetition (flat Indicator/Length/Information fields, or a list of such objects). Each Indicator must be 001; with Indicator 001 the Information must be EMVYES or EMVNOT. Patterns: section-absent, indicator-absent, indicator-empty, indicator-not-allowed, table-data-not-allowed, empty, absent. Stand-in values (e.g. format_synthesis when the DEV has no EMV profile) are judged too: the listed codes are the element's format.
- **Rule:** Segment 130 carries the EMV Additional Information Section; each repetition has Indicator 001 (EMV table data) and then Information EMVYES or EMVNOT.
- **Why:** 2026-5 marks the indicator, length and information fields as required, lists 001 (EMV table data) as the indicator value, and lists EMVYES and EMVNOT as the EMV table data values sent in a request.
- **Effect:** A missing section, an unknown indicator or an unknown table value cannot be interpreted by the host, so the device's EMV table-data capability is not exercised.
- **Fix:** Send Indicator 001 with EMVYES (device can receive EMV table data) or EMVNOT (it cannot).
- **Quotes:**
  - ✅ 12.20 EMV Request Data Segment, PDF p.271 (12-54), match `exact`: "7 191 EMV Additional Information Indicator 3 R Identifies the type of EMV additional information being transmitted."
  - ✅ 13.2 Element 191 EMV Additional Information Indicator, PDF p.479 (13-139), match `exact`: "Valid Codes/Values: Code Description 001 EMV table data"
  - ✅ Appendix T EMV Additional Information Data Layouts, PDF p.701 (T-1), match `exact`: "EMVYES This code indicates that the device is able to receive EMV Table Data. It is only sent in an EMV Transaction request. EMVNOT This code indicates that the device is unable to receive EMV Table Data. It is only sent in an EMV Transaction request."
- **Open question:** 2026-5 marks fields 7-9 as R and gives no rule for omitting the whole section, so an absent section is reported (pattern section-absent; 0 pilot cases). Appendix T also defines Table ID 002 (CARC) but describes it as returned in the response; it is therefore not accepted in requests.

<a id="req-emv-012"></a>
## REQ-EMV-012 - EMV Additional Information Length must equal the information's length

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "derived", "carried", "undeclared"]}`
- **Check:** `emv_additional_information_length` - For each EMV Additional Information repetition with 1-985 characters of Information (and Information not a declared negative target): Length must equal f'{len(Information):03d}'. Patterns: mismatch, format, empty, absent. corrected = expected.
- **Rule:** EMV Additional Information Length is three digits (001-985) and equals the number of characters of the EMV Additional Information in the same repetition.
- **Why:** 2026-5 defines EMV Additional Information Length as the length of EMV Additional Information, valid 001-985, and sends the section's elements without Field Separators, so the length delimits the information.
- **Effect:** A wrong length makes the host take too few or too many characters as EMV Additional Information and corrupts the end of Segment 130.
- **Fix:** Set the length to the character count of EMV Additional Information as three digits (006 for EMVYES or EMVNOT).
- **Quotes:**
  - ✅ 13.2 Element 192 EMV Additional Information Length, PDF p.480 (13-140), match `exact`: "Purpose: Identifies the length of EMV Additional Information."
  - ✅ 13.2 Element 192 EMV Additional Information Length, PDF p.480 (13-140), match `exact`: "Valid Codes/Values: 001–985"
  - ✅ 12.20 EMV Request Data Segment, PDF p.270 (12-53), match `exact`: "Field Separators are not present between the elements in EMV Additional Information Section."

<a id="req-emv-013"></a>
## REQ-EMV-013 - CA Public Key File Checksum must be 25 numeric digits when sent

- **Family / type / severity / scope / status:** EMV · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `capk_checksum_format` - When CA Public Key File Checksum is populated it must be exactly 25 numeric digits. Empty or absent values are not judged here (see REQ-EMV-014). Patterns: non-numeric, length-N.
- **Rule:** When populated, CA Public Key File Checksum is exactly 25 numeric digits.
- **Why:** 2026-5 defines CA Public Key File Checksum as a numeric element with a fixed length of 25 bytes.
- **Effect:** A checksum of the wrong length or with non-numeric characters breaks the field format and cannot match the checksum held by the host.
- **Fix:** Send the checksum as exactly 25 digits, or leave the field unpopulated.
- **Quotes:**
  - ✅ 13.2 Element 187 CA Public Key File Checksum, PDF p.476 (13-136), match `exact`: "Character Type: N Maximum Length: 25 bytes Representation: Fixed length of 25 bytes"

<a id="req-emv-014"></a>
## REQ-EMV-014 - CA Public Key File Checksum must be populated in every EMV request

- **Family / type / severity / scope / status:** EMV · Test data defect · Medium · `td` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["130"]}`
- **Check:** `capk_checksum_presence` - CA Public Key File Checksum must be populated (non-empty) in every Segment 130.
- **Rule:** Every EMV Financial Transaction Request populates CA Public Key File Checksum in Segment 130.
- **Why:** 2026-5 Element 187 says the checksum is required in the EMV Financial Transaction Request; the Segment 130 layout lists the field as optional.
- **Effect:** Without the checksum the host cannot tell whether the device holds the current CA Public Key File.
- **Fix:** Populate CA Public Key File Checksum with the 25-digit checksum currently in use at the device.
- **Quotes:**
  - ✅ 13.2 Element 187 CA Public Key File Checksum, PDF p.476 (13-136), match `exact`: "Processing Rules: Required in the EMV Financial Transaction Request."
  - ✅ 12.20 EMV Request Data Segment, PDF p.270 (12-53), match `exact`: "3 187 CA Public Key File Checksum 25 O Identifies the checksum received in the last CA Public Key download and currently in use at the host and device."
- **Open question:** Quarantined: Element 187 (p.476) says 'Required in the EMV Financial Transaction Request' while the 12.20 layout (p.270) marks field 3 as O (optional). Which one governs? If Element 187 governs, approve this rule; the pilot would show 0 findings (190/190 files populate the checksum).

<a id="req-emv-015"></a>
## REQ-EMV-015 - EMV Financial Transaction Request must contain Segment 130

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `emv_request_requires_segment_130` - For every EMV Financial Transaction Request without a Segment 130 (by Segment Type 130 or segment name): finding unless the step role or TC leg message contains reversal, void or cancel. Declared missing-segment negatives are suppressed centrally.
- **Rule:** Every EMV Financial Transaction Request contains the EMV Request Data Segment (No. 130), except on reversal-type steps, where EMV data is not required.
- **Why:** 2026-5 marks Segment 130 as required, the only segment required for all EMV financial transactions, says it always appears in Data Section No. 3 of the EMV request, and exempts only reversals from EMV data.
- **Effect:** Without Segment 130 the message is not a valid EMV request and cannot exercise any chip scenario.
- **Fix:** Add the EMV Request Data Segment with the chip data, or send the step as a Financial Transaction Request when no EMV data applies.
- **Quotes:**
  - ✅ 11.8.1 EMV Financial Transaction Request, PDF p.206 (11-43), match `exact`: "Contains the EMV data required for all EMV card transactions. This segment is the only segment required for all EMV financial transactions."
  - ✅ 12.20 EMV Request Data Segment, PDF p.270 (12-53), match `exact`: "It always appears in Data Section No. 3 of an EMV Financial Transaction Request."
  - ✅ 10.14.2.4 Supported Transaction Types, PDF p.161 (10-82), match `exact`: "EMV data is not required on Reversal transactions."

<a id="req-emv-016"></a>
## REQ-EMV-016 - Segment 130 must not be sent in a Financial Transaction Request

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `segment_130_only_in_emv_request` - Finding when a Financial Transaction Request (non-EMV) contains a Segment 130.
- **Rule:** A (non-EMV) Financial Transaction Request does not contain the EMV Request Data Segment (No. 130).
- **Why:** 2026-5 lists the segments a Financial Transaction Request may carry in Data Section No. 3 and Segment 130 is not among them; Segment 130 appears in Data Section No. 3 of an EMV Financial Transaction Request.
- **Effect:** The host does not expect EMV data in this message type, so the request is malformed or its chip data is ignored.
- **Fix:** Send the step as an EMV Financial Transaction Request, or remove Segment 130 and update Number of Segments.
- **Quotes:**
  - ✅ 11.1.1 Financial Transaction Request, PDF p.168 (11-5), match `exact`: "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9."
  - ✅ 12.20 EMV Request Data Segment, PDF p.270 (12-53), match `exact`: "It always appears in Data Section No. 3 of an EMV Financial Transaction Request."

<a id="req-emv-017"></a>
## REQ-EMV-017 - Initial chip-read request must be an EMV request with Segment 130

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"]}`; negative classes exempt: `['business_rule']`
- **Check:** `chip_entry_requires_segment_130` - For a Financial Transaction Request without Segment 130 on an initial step (TC leg follow_on is not true and the role is not completion, cancellation, reversal, timeout_reversal, void, void_return or moto_reversal, and no role/leg message contains reversal, void or cancel): read the PAN Entry Mode from positions 1-2 of Variable Information table 005 (or, when that table is absent, the TC leg entry_code). Finding when it is 05 or 07.
- **Rule:** An initial (not follow-up) request whose POS Entry Mode starts with 05 (ICC read) or 07 (contactless chip read) is sent as an EMV Financial Transaction Request carrying Segment 130.
- **Why:** 2026-5 defines entry modes 05 and 07 as chip reads, makes EMV chip data required in all EMV transactions, and carries that data in Segment 130, required for all EMV card transactions.
- **Effect:** A chip-read request without chip data cannot exercise EMV processing; the host sees a chip entry mode with no EMV data.
- **Fix:** Send the step as an EMV Financial Transaction Request with Segment 130, or set the POS Entry Mode to how the card was actually read.
- **Quotes:**
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "05 Integrated circuit card (ICC) read – CVV data reliable (used for EMV chip read) 07 Contactless chip read (used for contactless chip)"
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "Processing Rules: Required in all EMV transactions. EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions."
  - ✅ 11.8.1 EMV Financial Transaction Request, PDF p.206 (11-43), match `exact`: "Contains the EMV data required for all EMV card transactions. This segment is the only segment required for all EMV financial transactions."
- **Open question:** 2026-5 does not literally say 'POS Entry Mode 05/07 requires the EMV Financial Transaction Request'; the rule combines Appendix J ('used for EMV chip read'), Element 190 ('Required in all EMV transactions') and 11.8.1. Follow-up steps are exempt because Appendix J footnote 1 lets Voids and Completions reuse the original entry mode while passing only account number and expiration date, and 10.14.2.4 waives EMV data on reversals. Pilot: 82 follow-up FTR steps with entry mode 05/07 are exempt; the only initial hits are 2 business_rule negatives that deliberately send 05/07 on a keyed mail/phone request (exempted).

<a id="req-emv-018"></a>
## REQ-EMV-018 - Segment 130 must not be sent with a fallback or swipe entry mode

- **Family / type / severity / scope / status:** EMV · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"]}`; negative classes exempt: `['business_rule']`
- **Check:** `segment_130_not_with_non_chip_entry` - For any request that contains Segment 130: read the PAN Entry Mode (Variable Information table 005 positions 1-2, else TC leg entry_code). Finding when it is 79 or 80 (chip fallback) or 90 (magnetic stripe read).
- **Rule:** A request whose POS Entry Mode starts with 79 or 80 (chip fallback) or 90 (magnetic stripe read) does not carry the EMV Request Data Segment.
- **Why:** 2026-5 defines fallback as processing a chip card by magnetic stripe or manual entry because a chip transaction cannot be performed, and uses entry mode 90 when the card or device is not chip capable; no chip data exists in either case.
- **Effect:** The request claims both a chip read and a non-chip read, so neither the fallback nor the EMV scenario is exercised correctly.
- **Fix:** For a fallback or swipe test remove Segment 130 and send a Financial Transaction Request; for a chip test use a chip-read POS Entry Mode.
- **Quotes:**
  - ✅ 10.14.4 EMV Fallback Transaction Processing, PDF p.162 (10-83), match `exact`: "If a chip card is presented at a chip capable terminal and a chip transaction cannot be performed, then the merchant may process the chip card as a magnetic stripe read (swipe). The resultant transaction is referred to as a fallback transaction and must be properly identified as such in the authorization message."
  - ✅ 10.14.4 EMV Fallback Transaction Processing, PDF p.162 (10-83), match `exact`: "The card is NOT a chip card or The device is not chip capable and The card is swiped Send as a MSR Entry Mode of '90'or spec equivalent Regular MSR swipe transaction"
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "79 Contact and Contactless chip fallback to manual 80 Chip card capable – unaltered track data read (used for contact EMV fall back to swiped)"
- **Open question:** 79 (fallback to manual) is included because Appendix J calls it a chip fallback; 10.14.4 itself only describes the swipe fallback (80) and the regular swipe (90). Pilot: all 82 fallback steps use 79 on Financial Transaction Requests without Segment 130, so the rule raises 0 findings.

<a id="req-emv-019"></a>
## REQ-EMV-019 - EMV Chip Data must carry each data element once

- **Family / type / severity / scope / status:** EMV · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["130"], "value_kinds": ["literal", "stand_in", "derived", "carried", "undeclared"]}`
- **Check:** `emv_chip_data_duplicate_tags` - Parse EMV Chip Data (items read before any structural error); finding for each tag that occurs more than once.
- **Rule:** No tag occurs more than once in EMV Chip Data; a data element seen several times carries only its last value.
- **Why:** 2026-5 requires EMV Chip Data to contain the last value of a data element that appeared several times on the card to terminal interface, so each element is sent once.
- **Effect:** Repeated tags leave the host to guess which value applies, so the chip data is ambiguous.
- **Fix:** Keep only the last occurrence of each repeated tag and update the table length and both length fields.
- **Quotes:**
  - ✅ 13.2 Element 190 EMV Chip Data, PDF p.478 (13-138), match `exact`: "If the same data element appears several times on the card to terminal interface, this field must contain the last value that was present on the card to terminal interface during the transaction."

<a id="req-fld-001"></a>
## REQ-FLD-001 - Sequence Number is not six digits

- **Family / type / severity / scope / status:** FLD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "carried", "derived", "undeclared"]}`
- **Check:** `sequence_number_format` - Every SequenceNumber field of every segment must be exactly six digits (0-9).
- **Rule:** Sequence Number must be a fixed-length six-digit number.
- **Why:** 2026-5 defines Sequence Number (Element 86) as numeric with a fixed length of six digits.
- **Effect:** The request is rejected or cannot be matched to its follow-on transactions.
- **Fix:** Send the Sequence Number as exactly six digits, zero-padded on the left.
- **Quotes:**
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "Representation: Fixed length of six digits"
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "Each transaction has a unique Sequence Number."

<a id="req-fld-002"></a>
## REQ-FLD-002 - Prompt Code is not a 1-character Transaction Type plus a 3-character Card Type

- **Family / type / severity / scope / status:** FLD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["100"], "value_kinds": ["literal", "stand_in", "carried", "derived", "undeclared"]}`
- **Check:** `prompt_code_format` - Segment 100 Prompt Code of a financial request: Transaction Type exactly 1 alphanumeric character and Card Type exactly 3 alphanumeric characters (4 characters in total).
- **Rule:** In a financial request the Prompt Code must be four characters: one Transaction Type character followed by the three-character Card Type.
- **Why:** 2026-5 defines the financial Prompt Code (Element 78) as Transaction Type (one character) plus Card Type (three characters), and Card Type (Element 14) as fixed length of three alphanumeric characters.
- **Effect:** The host cannot identify the transaction type or card type, so the request is rejected or routed wrongly.
- **Fix:** Send Transaction Type as one Appendix G code character and Card Type as the three-character Appendix E code.
- **Quotes:**
  - ✅ 13.2 Element 78 Prompt Code, PDF p.400 (13-60), match `exact`: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
  - ✅ 13.2 Element 14 Card Type, PDF p.374 (13-34), match `exact`: "Representation: Fixed length of three alphanumeric characters"

<a id="req-fld-008"></a>
## REQ-FLD-008 - Full card discretionary data sent on a credit follow-up transaction

- **Family / type / severity / scope / status:** FLD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["CREDIT"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["100"], "value_kinds": ["literal", "stand_in", "carried", "derived", "runtime_link", "undeclared"]}`
- **Check:** `cdbd_truncated_on_credit_follow_up` - Card Type 020/080 (credit) and the step is a completion/capture, Purchase Reversal (8), Time-out Reversal (Z) or Cancellation (S). Finding when Card Discretionary Block Data is populated and is not exactly 4 digits.
- **Rule:** Credit completions, purchase reversals, time-out reversals and cancellations must carry only the 4-digit expiration date in Card Discretionary Block Data, with no other discretionary data.
- **Why:** 2026-5 credit track support requirements say these follow-up transactions contain only the account number and the 4-digit expiration date, and that follow-ups use truncated Track 2.
- **Effect:** The follow-up resends full card-read data that must not be stored or replayed, so the request does not represent a compliant follow-up.
- **Fix:** Send only the 4-digit expiration date in Card Discretionary Block Data on credit completions, purchase reversals, time-out reversals and cancellations.
- **Quotes:**
  - ✅ 10.1.8.2 Track Support Requirements, PDF p.94 (10-15..10-16), match `exact`: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format - YYMM). No other Card Discretionary Data field follows the 4-digit Expiration Date."
  - ✅ 10.1.8.2 Track Support Requirements, PDF p.95 (10-16), match `exact`: "This scenario applies only to the following credit transactions: ◊ Credit Completions ◊ Credit POS Purchase Reversals ◊ Credit Time Out Reversals ◊ Credit POS Cancellations ◊ Credit Cancellations"
  - ✅ 10.1.1.2 Track Support, PDF p.81 (10-2), match `exact`: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."
- **Open question:** Only the 4-digit length is enforced; the stated storage format is YYMM while keyed originals use MMYY, so the digit order on keyed follow-ups is not checked.

<a id="req-fld-009"></a>
## REQ-FLD-009 - Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format

- **Family / type / severity / scope / status:** FLD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `alternate_micr_with_tac` - Alternate MICR Indicator Y declares the alternate (RAW TOAD) MICR format; TAC-format MICR data (T...A...C...) must not carry Y.
- **Rule:** Alternate MICR Indicator Y is sent only when the MICR data is in the alternate RAW TOAD format; TAC-format MICR data leaves it empty.
- **Why:** 2026-5 defines the TAC format (T...A...C...) and states that Y indicates that the Alternate MICR format is being sent.
- **Effect:** The host parses TAC data as RAW TOAD, so the routing, account and check numbers are read incorrectly.
- **Fix:** Leave Alternate MICR Indicator empty for TAC-format MICR data, or send RAW TOAD MICR data with Y.
- **Quotes:**
  - ✅ 12.9 Check Data Segment, PDF p.242 (12-25), match `exact`: "Full MICR Line – TAC Format -  Example T999999999A999999999999999999C999999"
  - ✅ 12.9 Check Data Segment, PDF p.243 (12-26), match `exact`: "Merchants who want support for the RAW MICR format should send Alternate MICR Indicator."
  - ✅ 12.9 Check Data Segment, PDF p.245 (12-28), match `exact`: "Value ‘Y’ - Indicates that the Alternate MICR format is being sent from the terminal."

<a id="req-fld-010"></a>
## REQ-FLD-010 - Moneris Data holds only a table ID instead of <tag><len><data>

- **Family / type / severity / scope / status:** FLD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `moneris_tag_length_data` - Moneris Data (Element 213) is a sequence of <3-digit tag><3-digit length><data>.
- **Rule:** Moneris Data carries complete <tag><len><data> tables, for example tag 001 with length 048 and the 48-character SPDH header.
- **Why:** 2026-5 requires Moneris Data in <tag><len><data> format; Appendix V defines table 001 (SPDH header) with the fixed length 048.
- **Effect:** The Moneris authorizer receives no header, terminal or merchant data, so the request cannot be processed.
- **Fix:** Send complete Moneris tables (001 + 048 + SPDH header, 002 terminal ID, 003 merchant ID, ...).
- **Quotes:**
  - ✅ 13.2 Element 213 Moneris Data, PDF p.489 (13-149), match `exact`: "This data should be in <tag><len><data> format."
  - ✅ 13.2 Element 213 Moneris Data, PDF p.489 (13-149), match `exact`: "Any alpha-numeric characters, formatted in <tag><len><data> format."
  - ✅ Appendix V Moneris Data Layout, PDF p.704 (V-1), match `exact`: "Fixed Value: 048"

<a id="req-fld-011"></a>
## REQ-FLD-011 - WIC Discount Amount does not follow Account Type 97 / Amount Type 52 / currency / amount

- **Family / type / severity / scope / status:** FLD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `wic_discount_amount_format` - WIC Discount Amount (Element 153) entries are Account Type 97 + Amount Type 52 + Currency Code + C/D/0 + 12-digit amount.
- **Rule:** Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).
- **Why:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.
- **Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.
- **Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.
- **Quotes:**
  - ✅ 13.2 Element 153 WIC Discount Amount, PDF p.452 (13-112), match `exact`: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:"
  - ✅ 13.2 Element 153 WIC Discount Amount, PDF p.452 (13-112), match `loose`: "Account Type | 97"
  - ✅ 13.2 Element 153 WIC Discount Amount, PDF p.452 (13-112), match `loose`: "Amount Type | 52"

<a id="req-fld-012"></a>
## REQ-FLD-012 - WIC Product Data is not a Total Length followed by WIC subelements

- **Family / type / severity / scope / status:** FLD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `wic_product_data_format` - WIC Product Data (Element 154) starts with a 4-digit Total Length (000n, max 2997) followed by WIC subelements.
- **Rule:** WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).
- **Why:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.
- **Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.
- **Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.
- **Quotes:**
  - ✅ 13.2 Element 154 WIC Product Data, PDF p.453 (13-113), match `exact`: "Composed of two or more of the following subelements:"
  - ✅ 13.2 Element 154 WIC Product Data, PDF p.453 (13-113..13-114), match `exact`: "Identifies the total count of the bytes in the subelement to follow."

<a id="req-fld-013"></a>
## REQ-FLD-013 - Track 2 data is longer than 37 characters

- **Family / type / severity / scope / status:** FLD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `track2_combined_length` - For magnetic-stripe track reads (PAN Entry Mode 90, 91, 80 or 02) Account Number + Card Discretionary Block Data (Track 2) must not exceed 37 characters.
- **Rule:** For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.
- **Why:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.
- **Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.
- **Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.
- **Quotes:**
  - ✅ 13.2 Element 12 Card Discretionary Block Data, PDF p.371 (13-31), match `exact`: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "Magnetic stripe read with full track data1 sent to the host"
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "Full contactless magnetic stripe read with track data1 sent to the host"

<a id="req-lif-001"></a>
## REQ-LIF-001 - Follow-up does not reuse the original transaction's Sequence Number

- **Family / type / severity / scope / status:** LIF · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition']`
- **Check:** `followup_sequence_equals_original` - Rebuild the flow from each step's Prompt Code Transaction Type (8/C reversal, Z TOR, S cancellation, U void of return; 0/4/6 after an Authorization Only with role completion or follow_on = completion). Original = declared link_defs from_step (resolved through follow-ups) else nearest earlier new transaction or completion. Finding when follow-up SequenceNumber != original SequenceNumber.
- **Rule:** A completion, purchase reversal or void, mail/phone reversal, time-out reversal, Authorization Only Reversal or void of merchandise return must carry the same Sequence Number as the original request it completes or reverses.
- **Why:** ATL105 2026-5 says the Sequence Number identifies a transaction for its whole life: a preauthorized completion reuses the Authorization Only number, and reversals, voids, time-out reversals and Authorization Only Reversals use the number of the original request.
- **Effect:** The host cannot match the follow-up to its original, so it is processed as unmatched and the lifecycle the test case describes is not exercised.
- **Fix:** Set the follow-up step's Sequence Number to the value sent in the original request of the same test case.
- **Quotes:**
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request."
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original transaction request."
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "Sequence Number must persist in all the subsequent transactions that are associated with the initial authorization request."

<a id="req-lif-002"></a>
## REQ-LIF-002 - New transaction reuses a Sequence Number already used in the test case

- **Family / type / severity / scope / status:** LIF · Test data defect · Medium · `td` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request", "Totals Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition']`
- **Check:** `new_request_sequence_unique` - For each step classified as a new transaction (including Totals Requests), finding when its SequenceNumber equals the SequenceNumber of any earlier step.
- **Rule:** Every new request of a test case (purchase, authorization, return, inquiry, split-tender payment, totals request or a new purchase after a time-out reversal) must use a Sequence Number not used by any earlier step.
- **Why:** ATL105 2026-5 says each transaction has a unique Sequence Number and that every new financial transaction request should be assigned a new Sequence Number.
- **Effect:** The host may treat the new request as a duplicate or as a follow-up of the earlier one, so the step does not test what it claims.
- **Fix:** Give the new request its own Sequence Number, different from all earlier steps; reuse a number only on follow-ups.
- **Quotes:**
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "Each transaction has a unique Sequence Number."
  - ✅ 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (2-5), match `exact`: "Each time any financial transaction request is forwarded to BUYPASS, the financial transaction should be assigned a new Sequence Number by the customer’s host/controller/POS system."
- **Open question:** Quarantined 2026-12-13: the only pilot hits are Visa estimated/incremental authorization flows, where Appendix AE (PDF p.729) requires the incremental request to contain the same Sequence Number as the estimated or initial request. Re-enable only with an exemption for those flows.

<a id="req-lif-003"></a>
## REQ-LIF-003 - Follow-up that must reference the original approval has no Approval Number

- **Family / type / severity / scope / status:** LIF · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition']`
- **Check:** `followup_approval_number_present` - Finding when a completion, reversal (8/C) or cancellation (S) step has an empty or absent ApprovalNumber (presence only; the value is a runtime link).
- **Rule:** Purchase reversals and voids, mail/phone reversals, Authorization Only Reversals (cancellations) and preauthorized completions must carry the Approval Number of the original transaction.
- **Why:** ATL105 2026-5 makes the Approval Number required on reversals for matching to the original, requires it present and identical in an Authorization Only Reversal, and treats a Purchase Request carrying it as preauthorized.
- **Effect:** The host cannot match the reversal to the original approval, and a completion goes out for a new authorization instead of capturing the preauthorized one.
- **Fix:** Populate the Approval Number with the value returned in the original transaction's response (a runtime value) on the follow-up step.
- **Quotes:**
  - ✅ 13.2 Element 5 Approval Number, PDF p.368 (13-28), match `exact`: "Required on reversals for matching information to the original purchase."
  - ✅ 10.1.2.2 Authorization Only Reversal Transaction, PDF p.85 (10-6), match `exact`: "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction."

<a id="req-lif-004"></a>
## REQ-LIF-004 - New purchase request carries an Approval Number, so it is not authorized online

- **Family / type / severity / scope / status:** LIF · Test data defect · High · `td` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `new_purchase_without_approval_number` - Finding when a step with Prompt Code Transaction Type 0, 4 or 6 that is classified as a new transaction (not a completion) has a non-empty ApprovalNumber.
- **Rule:** A Purchase/Capture, customer-activated Purchase/Capture or Mail/Phone Purchase that starts a new transaction must not carry an Approval Number; only a preauthorized completion carries one.
- **Why:** ATL105 2026-5 states that if an Approval Number is included in a Purchase Request, the request is considered preauthorized and BUYPASS does not go out for authorization.
- **Effect:** The host treats the purchase as already approved and skips issuer authorization, so the approval, decline or partial approval the test expects cannot occur.
- **Fix:** Leave the Approval Number empty on new purchase requests; send it only on completions and reversals that reference an earlier approval.
- **Quotes:**
  - ✅ 13.2 Element 5 Approval Number, PDF p.368 (13-28), match `exact`: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization."
- **Open question:** Duplicate of REQ-PRS-002 (same check, same 2026-5 quote, same findings); kept out of the report so the defect is counted once.

<a id="req-lif-005"></a>
## REQ-LIF-005 - Time-out reversal is not sent from the original transaction's device

- **Family / type / severity / scope / status:** LIF · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition']`
- **Check:** `tor_terminal_equals_original` - Finding when a TOR (Z) step's TerminalIdentifier differs from its original's TerminalIdentifier (relation between two values of the same test case).
- **Rule:** A time-out reversal must carry the same Terminal Identifier as the financial transaction request it reverses.
- **Why:** ATL105 2026-5 states that a TOR must be sent from the same device as the original financial transaction request that resulted in the TOR; the Terminal Identifier identifies that device.
- **Effect:** The reversal comes from another device, so the host cannot match it to the timed-out transaction.
- **Fix:** Use the original step's Terminal Identifier on the time-out reversal step.
- **Quotes:**
  - ✅ 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (2-5), match `exact`: "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR."

<a id="req-lif-006"></a>
## REQ-LIF-006 - Follow-up sends full card discretionary data instead of only the expiration date

- **Family / type / severity / scope / status:** LIF · Test data defect · Medium · `td` · **quarantined**
- **Applies to:** `{"programs": ["CREDIT"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `followup_card_data_expiry_only` - Finding when a follow-up step's CardDiscretionaryBlockData is not exactly 4 digits (corrected = first 4 digits when longer). Length/structure check, so stand-in values are judged.
- **Rule:** On credit follow-ups (completions, reversals and voids, time-out reversals, cancellations, voids of merchandise return) Card Discretionary Block Data must hold only the 4-digit expiration date, with no other discretionary data.
- **Why:** ATL105 2026-5 says all follow-up transactions should use truncated Track 2, and that credit completions, purchase reversals, time-out reversals and cancellations contain only the Account Number and the 4-digit expiration date.
- **Effect:** The follow-up carries stored full track data, which the credit regulatory requirements forbid.
- **Fix:** Send only the card's 4-digit expiration date (YYMM) in Card Discretionary Block Data on the follow-up step.
- **Quotes:**
  - ✅ 10.1.1.2 Track Support, PDF p.81 (10-2), match `exact`: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."
  - ✅ 10.1.8.2 Track Support Requirements, PDF p.94 (10-15..10-16), match `exact`: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). No other Card Discretionary Data field follows the 4-digit Expiration Date."
  - ✅ 10.1.8.2 Track Support Requirements, PDF p.95 (10-16), match `exact`: "This scenario applies only to the following credit transactions: ◊ Credit Completions ◊ Credit POS Purchase Reversals ◊ Credit Time Out Reversals ◊ Credit POS Cancellations ◊ Credit Cancellations"
- **Open question:** Overlaps REQ-FLD-008. REQ-FLD-008 is limited to exactly the credit transactions listed on PDF p.95 (completions, POS purchase reversals, time-out reversals, POS cancellations, cancellations); this broader follow-up reading is held back until you decide whether other follow-ups are covered.

<a id="req-lif-007"></a>
## REQ-LIF-007 - Follow-up expiration date is not in YYMM storage format

- **Family / type / severity / scope / status:** LIF · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["CREDIT"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `followup_expiry_yymm` - For completion, reversal (Transaction Type 8), TOR and cancellation steps whose CardDiscretionaryBlockData is 4 digits: finding when positions 3-4 are not 01-12 (corrected = swapped pairs when positions 1-2 are a month).
- **Rule:** On credit completions, purchase reversals and voids, time-out reversals and cancellations the 4-digit expiration date in Card Discretionary Block Data must be in YYMM order (year, then month 01-12).
- **Why:** ATL105 2026-5 specifies the follow-up card data as the Account Number followed by the 4-digit Expiration Date in storage format YYMM; a manually keyed original uses MMYY.
- **Effect:** The follow-up carries an expiration date whose month part is not a valid month.
- **Fix:** Send the expiration date as YYMM on the follow-up; for a keyed original entered as MMYY, swap the two digit pairs.
- **Quotes:**
  - ✅ 10.1.8.2 Track Support Requirements, PDF p.94 (10-15..10-16), match `exact`: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). No other Card Discretionary Data field follows the 4-digit Expiration Date."
  - ✅ 13.2 Element 12 Card Discretionary Block Data, PDF p.372 (13-32), match `exact`: "For a card whose number has been manually entered, the expiration date is in MMYY format, and the other required data depends upon the application."
- **Open question:** Follow-ups of keyed originals: Element 12 keeps MMYY for manual entry, section 10.1.8.2 requires YYMM on follow-ups; confirm the conversion is expected.

<a id="req-lif-008"></a>
## REQ-LIF-008 - Follow-up POS entry mode does not persist from the original transaction

- **Family / type / severity / scope / status:** LIF · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["CREDIT", "DEBIT"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `followup_pan_entry_mode` - Compare table 005 positions 1-2 of a follow-up with those of its root original: root 90 -> completion/reversal must be 02, TOR/cancellation 90 or 02; otherwise equal to the root's mode.
- **Rule:** The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.
- **Why:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.
- **Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.
- **Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.
- **Quotes:**
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table."
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used."
- **Open question:** Appendix J names only Voids and Completions for the 90->02 exception; time-out reversals and cancellations of a 90 original currently accept 90 or 02.

<a id="req-lif-009"></a>
## REQ-LIF-009 - Reversal or time-out reversal amount differs from the original requested amount

- **Family / type / severity / scope / status:** LIF · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition']`
- **Check:** `reversal_amount_equals_original` - For reversal (8/C) and TOR steps whose leg does not declare requires_prior_outcome = partial: finding per differing amount field when Fuel+Nonfuel+Tax+Cash differs from the original's total.
- **Rule:** A purchase reversal, void or mail/phone reversal of a fully approved transaction, and a time-out reversal, must carry the amounts of the original request; partial reversals are not supported.
- **Why:** ATL105 2026-5 states BUYPASS supports reversal of a partially approved original authorization and NOT a partial reversal of an original transaction; after a partial approval the reversal uses the approved amount.
- **Effect:** The host receives a partial or excess reversal that it does not support.
- **Fix:** Set the reversal amounts to those of the original request (after a partial approval, to the approved amount from the response).
- **Quotes:**
  - ✅ 10.1.2.1 Partial Approval Transaction, PDF p.84 (10-5), match `exact`: "BUYPASS supports reversal of a partially approved original authorization and NOT a partial reversal of an original transaction."
  - ✅ 10.1.2.1 Partial Approval Transaction, PDF p.84 (10-5), match `exact`: "The amount in a Reversal (Void) request must be the amount approved in the original transaction response when a transaction has been partially approved."

<a id="req-lif-010"></a>
## REQ-LIF-010 - Time-out reversal after a partial approval uses the approved amount

- **Family / type / severity / scope / status:** LIF · Test design defect · High · `td` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `tor_after_partial_amount` - For TOR steps whose leg declares requires_prior_outcome = partial: finding when the amounts differ from the original request.
- **Rule:** After a partially approved original, the time-out reversal amount must be the amount requested in the original transaction (credit section reading).
- **Why:** ATL105 2026-5 section 10.1.2.1 says the amount in a TOR request must be the amount requested in the original transaction response when a transaction has been partially approved.
- **Effect:** The time-out reversal reverses a different amount than the credit section prescribes.
- **Fix:** Once the reading is confirmed, carry the original request amount on the time-out reversal instead of the response's approved amount.
- **Quotes:**
  - ✅ 10.1.2.1 Partial Approval Transaction, PDF p.84 (10-5), match `exact`: "The amount in a TOR request must be the amount requested in the original transaction response when a transaction has been partially approved."
  - ✅ 10.2.2.1 Partial Approval Transaction (debit), PDF p.98 (10-19), match `exact`: "The amount in a TOR request must be the amount approved in the original transaction response when a transaction has been partially approved."
- **Open question:** 2026-5 conflict: credit 10.1.2.1 says TOR amount = amount 'requested', while 10.1.6.4.4 (FSA) and 10.2.2.1 (debit) say 'approved'. Pilot: 8 TOR steps use the approved amount (would fire under the credit reading, 0 under the other).

<a id="req-lif-011"></a>
## REQ-LIF-011 - Time-out reversal reverses a transaction type that does not allow one

- **Family / type / severity / scope / status:** LIF · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`; negative classes exempt: `['invalid_state_transition', 'business_rule']`
- **Check:** `tor_original_type_and_order` - For every TOR: finding when its original's Transaction Type is not 0/4/6, or when a new request or Totals Request sits between the original and the TOR (earlier TOR retries excepted).
- **Rule:** A time-out reversal may only follow a Purchase/Capture, customer-activated Purchase/Capture or Mail/Phone Purchase (including a preauthorized completion), and is sent before any new request from the device.
- **Why:** ATL105 2026-5 says a TOR is generated for unsuccessful POS or CAT Purchase/Capture and Mail/Phone Purchase transactions, that an Authorization Only is cancelled instead, and that a queued TOR goes ahead of the next financial transaction.
- **Effect:** The flow describes a reversal the host does not support or receives out of order.
- **Fix:** Reverse authorizations with a Cancellation (S) and place each time-out reversal directly after the transaction it reverses.
- **Quotes:**
  - ✅ 2.3 Unsuccessful Financial Transactions, PDF p.39 (2-4), match `exact`: "A TOR is generated when any of the following transactions is unsuccessful: • POS Purchase/Capture transaction • CAT Purchase/Capture transaction • Mail/Phone Purchase transaction"
  - ✅ 2.3.4 Summary of TOR Processing Rules, PDF p.47 (2-12), match `exact`: "A TOR can only be sent for financial transactions. To remove the hold on an authorization only transaction, the device must send a cancellation transaction instead of a TOR."

<a id="req-lif-012"></a>
## REQ-LIF-012 - Time-out reversal attempted more than three times

- **Family / type / severity / scope / status:** LIF · Test design defect · Medium · `tc` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`; negative classes exempt: `['invalid_state_transition']`
- **Check:** `tor_attempt_limit` - Count TOR steps per original; finding at attempt max_attempts + 1.
- **Rule:** A test case must not send more than three time-out reversal attempts for the same original transaction.
- **Why:** ATL105 2026-5 summarizes the TOR rules: a TOR should never be attempted more than 3 times.
- **Effect:** The flow exercises retry behaviour outside the documented limit.
- **Fix:** Limit the time-out reversal retries for one original transaction to three attempts.
- **Quotes:**
  - ✅ 2.3.4 Summary of TOR Processing Rules, PDF p.47 (2-12), match `exact`: "A TOR should never be attempted more than 3 times."
- **Open question:** Section 2.3.1 also says 'three attempts on each available connection route'; the rule uses the 2.3.4 limit of 3 per test case.

<a id="req-lif-013"></a>
## REQ-LIF-013 - Follow-up references an original transaction of the wrong type

- **Family / type / severity / scope / status:** LIF · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`; negative classes exempt: `['invalid_state_transition', 'business_rule']`
- **Check:** `followup_original_type` - For cancellation/completion/void-of-return/reversal steps: finding when the original's Transaction Type is not in the allowed set (S, completion: 3/5/B; U: 7; 8: 0/4/6; C: 0/4/6 within a 6/B flow).
- **Rule:** A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.
- **Why:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.
- **Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.
- **Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).
- **Quotes:**
  - ✅ Appendix G Valid Transaction Type Codes, PDF p.546 (G-2), match `exact`: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction."
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])."
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request."

<a id="req-lif-014"></a>
## REQ-LIF-014 - Prompt Code Transaction Type does not match the step's role

- **Family / type / severity / scope / status:** LIF · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition', 'business_rule']`
- **Check:** `prompt_transaction_type_matches_leg` - Finding when the TD Prompt Code TransactionType differs from tx_legs[].code or is outside the role's allowed set (role_transaction_types defaults in the check).
- **Rule:** The Transaction Type in each step's Prompt Code must equal the step's declared leg code and be a valid Appendix G code for its lifecycle role (for example Z for a time-out reversal, S for a cancellation).
- **Why:** ATL105 2026-5 says position 1 of a financial Prompt Code is the Transaction Type from Appendix G, which assigns one code to each transaction type.
- **Effect:** The host processes the step as a different transaction type than the flow intends.
- **Fix:** Set the Prompt Code Transaction Type to the Appendix G code of the step's role.
- **Quotes:**
  - ✅ 13.2 Element 78 Prompt Code, PDF p.401 (13-61), match `exact`: "In the case of a financial transaction, position no. 1 is the Transaction Type (For a list of valid entries, please see Appendix G. Valid Transaction Type Codes.); and position nos. 2–4 are the Card Type (For a list of valid entries, please see Appendix E. Valid Card Type Codes.)."
  - ✅ Appendix G Valid Transaction Type Codes, PDF p.546 (G-2), match `exact`: "Z Time-out Reversal Time-out reversal"

<a id="req-lif-015"></a>
## REQ-LIF-015 - Local Date and Local Time sent on a transaction that does not carry it

- **Family / type / severity / scope / status:** LIF · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `local_date_time_only_on_capture_and_tor` - Finding when LocalDateandLocalTime is populated and the Transaction Type is not 0, 4 or Z (6 also allowed on a completion; S allowed for DEBIT programs).
- **Rule:** Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.
- **Why:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.
- **Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.
- **Fix:** Leave Local Date and Local Time empty on this step.
- **Quotes:**
  - ✅ 13.2 Element 49 Local Date and Local Time, PDF p.388 (13-48), match `exact`: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions."
  - ✅ 13.2 Element 49 Local Date and Local Time, PDF p.388 (13-48), match `exact`: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction."
- **Open question:** Is a new (not preauthorized) Purchase/Capture 0/4 a 'POS and CAT Capture transaction'? Currently allowed; Appendix B's POS purchase example leaves the field empty. Flagging them would add the new purchase steps of the pilot.

<a id="req-lif-016"></a>
## REQ-LIF-016 - Time-out reversal does not carry the terminal local date and time

- **Family / type / severity / scope / status:** LIF · Test data defect · Low · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `tor_local_date_time_present` - Finding when a TOR (Z) step has an empty or absent LocalDateandLocalTime.
- **Rule:** A time-out reversal should carry the terminal Local Date and Local Time.
- **Why:** ATL105 2026-5 Element 49 says merchants should also send terminal local date and time for Time-out Reversal transactions.
- **Effect:** The host cannot pass the reversal's local date and time to the card association.
- **Fix:** Populate Local Date and Local Time (MMDDYYHHMM) on the time-out reversal step.
- **Quotes:**
  - ✅ 13.2 Element 49 Local Date and Local Time, PDF p.388 (13-48), match `exact`: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions."

<a id="req-lif-017"></a>
## REQ-LIF-017 - Retried follow-up uses different card credentials than the first attempt

- **Family / type / severity / scope / status:** LIF · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "stand_in", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition']`
- **Check:** `retry_same_credentials` - A retry = later follow-up with the same kind, Transaction Type and original as an earlier one; finding when AccountNumber or CardDiscretionaryBlockData differs from the first attempt.
- **Rule:** When a follow-up (reversal, completion, cancellation, void of return or time-out reversal) is retried, the retry must carry the same Account Number and Card Discretionary Block Data as the first attempt.
- **Why:** ATL105 2026-5 says that in the event of a retry of a follow-on transaction, the merchant should use the same credentials for the retry as were used in the initial attempt.
- **Effect:** The retry no longer matches the first attempt, so the host may treat it as a different request.
- **Fix:** Copy the Account Number and Card Discretionary Block Data of the first attempt into every retry step.
- **Quotes:**
  - ✅ 13.2 Element 2 Account Number, PDF p.365 (13-25), match `exact`: "In the event of a ‘Retry’ of a ‘Follow-on’ transaction (Reversals, Completions, Cancellations, Void of Merchandise Return, and Timeout reversals) by the merchant, the merchant should use the same credentials for the retry as were used in the initial attempt."

<a id="req-lif-018"></a>
## REQ-LIF-018 - Partial-approval flow built on a transaction that does not support partial approval

- **Family / type / severity / scope / status:** LIF · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["CREDIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`; negative classes exempt: `['invalid_state_transition']`
- **Check:** `partial_approval_original_supported` - For legs declaring requires_prior_outcome = partial: finding when the original's Transaction Type is not 0/3/5 or its PartialApprovalIndicator is not 1.
- **Rule:** A follow-up that depends on a partial approval needs an original POS Purchase, POS Authorization Only or CAT Authorization Only sent with Partial Approval Indicator 1.
- **Why:** ATL105 2026-5 lists Partial Approval as supported only for POS Purchase, POS Authorization Only and CAT Authorization Only, returned when Partial Approval Indicator 1 is sent.
- **Effect:** The original cannot be partially approved, so the step relying on the partial approval cannot be exercised.
- **Fix:** Base partial-approval flows on a POS Purchase, POS Authorization Only or CAT Authorization Only original with Partial Approval Indicator 1.
- **Quotes:**
  - ✅ 10.1.2.1 Partial Approval Transaction, PDF p.84 (10-5), match `exact`: "Partial Approval transactions are supported for: • POS Purchase • POS Authorization Only • CAT Authorization Only"
  - ✅ 10.1.2.1 Partial Approval Transaction, PDF p.84 (10-5), match `exact`: "Note: This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121)."

<a id="req-lif-019"></a>
## REQ-LIF-019 - Debit void or completion sends full card discretionary (track) data

- **Family / type / severity / scope / status:** LIF · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["DEBIT"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `debit_followup_track_data` - Debit voids/reversals (8) and completions pass only the account number and expiration date (YYMM).
- **Rule:** A debit void or completion carries only the Account Number and the 4-digit expiration date, not the full track data.
- **Why:** 2026-5 Appendix J states that previously authorized credit and debit transactions (voids and completions) can only pass the account number and expiration date.
- **Effect:** Full track data is stored and resent against debit authorizer regulatory requirements.
- **Fix:** Send only the 4-digit expiration date (YYMM) in Card Discretionary Block Data on debit voids and completions.
- **Quotes:**
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS."

<a id="req-msg-001"></a>
## REQ-MSG-001 - Number of Segments does not match the segments in the message

- **Family / type / severity / scope / status:** MSG · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`; negative classes exempt: `['deliberate_violation_missing_segment']`
- **Check:** `number_of_segments` - Number of Segments (header) must be 1-2 digits and numerically equal to the number of data segments in the message.
- **Rule:** Number of Segments must give, in up to two digits, the number of data segments the request actually contains.
- **Why:** 2026-5 defines Number of Segments as the number of BUYPASS-defined data segments included in the request.
- **Effect:** The host reads the wrong number of segments, so the request is parsed incorrectly or rejected.
- **Fix:** Set Number of Segments to the count of data segments sent in the request.
- **Quotes:**
  - ✅ 13.2 Element 63 Number of Segments, PDF p.395 (13-55), match `exact`: "Identifies the number of BUYPASS-defined data segments included in the Financial Transaction Request, Totals Request, Loyalty Card Transaction Request, and Electronic Mail Request."
  - ✅ 13.2 Element 63 Number of Segments, PDF p.395 (13-55), match `exact`: "Representation: Variable length of up to two digits"

<a id="req-msg-006"></a>
## REQ-MSG-006 - Segment Length has the wrong number of digits

- **Family / type / severity / scope / status:** MSG · Test data defect · High · `td` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `segment_length_digit_count` - Segment Length has 4 digits for segments 103, 114, 115, 118, 120, 130, 131 and 3 digits for every other segment.
- **Rule:** Segment Length uses four digits only for the seven listed segments and three digits for all other segments.
- **Why:** 2026-5 Element 84 limits four-digit Segment Length to seven named segments and forbids it for any other segment.
- **Effect:** The host misreads the segment length field and the segment boundary.
- **Fix:** Write Segment Length with four digits for the seven listed segments and three digits otherwise.
- **Quotes:**
  - ✅ 13.2 Element 84 Segment Length, PDF p.406 (13-66), match `exact`: "Segment Length has a length of four digits in the following seven instances only"
  - ✅ 13.2 Element 84 Segment Length, PDF p.406 (13-66), match `exact`: "It cannot have a length of 4 digits when sending any other segment."
- **Open question:** Quarantined: check not implemented in time; profile shows no deviation in the pilot.

<a id="req-msg-007"></a>
## REQ-MSG-007 - Standard Message Data Segment length does not match its fields and separators

- **Family / type / severity / scope / status:** MSG · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["100"], "value_kinds": ["literal", "derived", "carried", "undeclared"]}`
- **Check:** `segment_length_formula_100` - Expected = sum over the transmitted Segment 100 fields in Field No. order of (length of the field value + 1 Field Separator). Segment Type and Segment Length (3 digits) are counted; a field present but not populated counts its Field Separator only; trailing unpopulated fields are not transmitted and not counted; the Prompt Code object counts Transaction Type + Card Type. Finding when the Segment Length value differs from the expected value (rendered as 3 digits).
- **Rule:** The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.
- **Why:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.
- **Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.
- **Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.
- **Quotes:**
  - ✅ 13.2 Element 84 Segment Length, PDF p.406 (13-66), match `exact`: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements."
  - ✅ 12.1 Standard Message Data Segment, PDF p.223 (12-6), match `exact`: "Identifies the data segment's length, including Segment Type's length and Field Separators."
  - ✅ 12.1 Standard Message Data Segment, PDF p.223 (12-6), match `exact`: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator."
- **Open question:** Counting convention (match rate over all 916 Segment-100 files): A) all transmitted fields incl. Segment Type/Length, +1 separator each, empty middle fields count 1, trailing empty fields dropped = 8/916 (0.9%) [implemented]; A without dropping trailing empties = 8/916; A minus last separator = 0/916; A without Segment Type = 0/916; A without Segment Type and Length = 0/916; separators only after populated fields = 0/916; data lengths only = 0/916; data lengths minus 1 (equivalently Prompt Code counted as 3 characters, no separators) = 908/916 (99.1%); data + separators between fields only = 0/916.
- **Open question:** Supporting evidence: in the same pilot files Segment 111 lengths match convention A in 896/916, and Appendix B worked examples for Segments 102 (049) and 111 (054) match A exactly. The Appendix B Segment 100 example (078) equals A only up to the Sequence Number field although its message shows three more fields (82 under A), and the Appendix AA TransArmor examples (424/126) are marked illustrative and match no simple formula. Please confirm A.

<a id="req-msg-008"></a>
## REQ-MSG-008 - NFC Payment Tokenization Data Segment is sent without its Segment Type 123

- **Family / type / severity / scope / status:** MSG · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `nfc_segment_type` - The NFC Payment Tokenization Data Segment (JSON key) must carry Segment Type 123.
- **Rule:** Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.
- **Why:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.
- **Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.
- **Fix:** Set Segment Type to 123 and recompute the Segment Length.
- **Quotes:**
  - ✅ 12.19 NFC Payment Tokenization Data Segment, PDF p.267 (12-50), match `exact`: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment"
  - ✅ 12.19 NFC Payment Tokenization Data Segment, PDF p.267 (12-50), match `exact`: "Identifies the type of data segment being formatted."
  - ✅ 12.19 NFC Payment Tokenization Data Segment, PDF p.267 (12-50), match `exact`: "Fixed value:  123"

<a id="req-msg-009"></a>
## REQ-MSG-009 - Loyalty Card Data Segment is sent without its Segment Type 108

- **Family / type / severity / scope / status:** MSG · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `loyalty_segment_type` - The Loyalty Card Data Segment (JSON key) must carry Segment Type 108.
- **Rule:** Field 1 of Data Segment No. 108 is the required Segment Type with the fixed value 108.
- **Why:** 2026-5 defines Segment Type as required (R) with the fixed value 108 for the Loyalty Card Data Segment; an empty value does not identify the segment.
- **Effect:** The loyalty data cannot be located, and a negative test that targets another loyalty field fails for this unintended reason instead.
- **Fix:** Set Segment Type to 108; keep only the declared negative target wrong.
- **Quotes:**
  - ✅ 12.7 Loyalty Card Data Segment, PDF p.238 (12-21), match `exact`: "This section describes Data Segment No. 108, Loyalty Card Data Segment."
  - ✅ 12.7 Loyalty Card Data Segment, PDF p.238 (12-21), match `exact`: "Fixed value:  108"

<a id="req-prd-001"></a>
## REQ-PRD-001 - Product Code Data Segment length does not match its content

- **Family / type / severity / scope / status:** PRD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "derived", "carried", "undeclared"]}`
- **Check:** `segment_length_102` - Expected = 3 (Segment Type) + 1 (Field Separator) + 3 (Segment Length) + 1 (Field Separator) + len(Service Level) + len(Number of Products) + for every product entry [len(Product Code) + len(Unit of Measure) + len(Quantity) + 1 (Product Data Field Delimiter) + len(Unit Price) + 1 (Product Data Field Delimiter) + len(Product Amount) + 1 (Product Data Field Delimiter, or the closing Field Separator after the last product)]. Lengths are character counts of the JSON values. Finding when Segment Length is not this number written as 3 zero-padded digits. Appendix B check: 102\|049\|S 02 001 G 34170\31199\500\ 411 U 010\2179\1790\| = 49.
- **Rule:** Segment Length of the Product Code Data Segment counts Segment Type, Segment Length, every product data element, the Field Separators after Segment Type and Segment Length, two Product Data Field Delimiters per product, and one delimiter or the closing Field Separator after each Product Amount.
- **Why:** ATL105 2026-5 defines Segment Length as the segment length including Segment Type and Field Separators, and places separators or Product Data Field Delimiters after Segment Type, Segment Length, Quantity, Unit Price and every Product Amount.
- **Effect:** A wrong Segment Length makes the host mis-parse the product data and the rest of the message, so the request fails on format instead of testing its intent.
- **Fix:** Recompute Segment Length from the values in the segment with the counting rule above and write it as three digits.
- **Quotes:**
  - ✅ 12.3 Product Code Data Segment, PDF p.230 (12-13), match `exact`: "Identifies the data segment's length, including Segment Type's length and Field Separators."
  - ✅ 12.3 Product Code Data Segment, PDF p.229 (12-12), match `exact`: "A Field Separator always follows Segment Type and Segment Length. A Field Separator follows Product Amount when Product Amount is the very last element in the segment. When a field is not populated, still send the Field Separator. A Product Data Field Delimiter always follows Quantity and Unit Price. A Product Data Field Delimiter follows Product Amount when Product Amount is not the last element in the segment."
  - ✅ Appendix B. POS Purchase Example, PDF p.508 (B-4), match `exact`: "Identifies the length (49 bytes) of the Product Code Data Segment, including Field Separators and Product Data Field Delimiters."
- **Open question:** Counting conventions and pilot match rates over all Segment 102 files: (A, implemented) all elements + 2 Field Separators + 3 separators per product = 129/129; (B) without the closing Field Separator = 0/129; (C) without Segment Type/Segment Length and their separators = 0/129; (D) without Product Data Field Delimiters = 0/129. A reproduces the Appendix B example (49 bytes). Please approve A.

<a id="req-prd-002"></a>
## REQ-PRD-002 - Number of Products does not match the product entries sent

- **Family / type / severity / scope / status:** PRD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared", "omitted"]}`
- **Check:** `number_of_products` - Count the product entries (groups of Product Code, Unit of Measure, Quantity, Unit Price, Product Amount; flat keys or a list). Finding when there are none, more than 10, or Number of Products is not the count as two zero-padded digits.
- **Rule:** Number of Products is two digits (01-10, single digits zero-padded) and equals the number of product entries sent in the Product Code Data Segment; at most ten products are allowed.
- **Why:** ATL105 2026-5 defines Number of Products as the count of products reported for the transaction, requires a leading zero for single digits and allows at most ten products in the segment.
- **Effect:** The host uses the count to parse the repeated product data; a wrong count misaligns or truncates the products.
- **Fix:** Set Number of Products to the number of product entries actually sent, as two digits, and send no more than ten products.
- **Quotes:**
  - ✅ 13.2 Element 62 Number of Products, PDF p.394 (13-54), match `exact`: "Fixed length of two digits Purpose: Identifies the count of products reported for a transaction. Processing Rules: Always precede single digits (1-9) with a zero (01-09). Valid Codes/Values: 01-10"
  - ✅ 12.3 Product Code Data Segment, PDF p.229 (12-12), match `exact`: "A maximum of ten products is allowed in the segment."

<a id="req-prd-003"></a>
## REQ-PRD-003 - Service Level or Unit of Measure is not a defined code

- **Family / type / severity / scope / status:** PRD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared", "omitted"]}`
- **Check:** `code_lists_102` - Service Level must be one of the listed codes; each product's Unit of Measure must be one of the listed codes; a single digit 0-9 is accepted (private use); empty or any other value is a finding.
- **Rule:** Service Level is one of the listed sale-type codes and each product's Unit of Measure is one of the listed measure codes; digits are accepted as private-use codes. Both fields are required.
- **Why:** ATL105 2026-5 lists the valid Service Level and Unit of Measure codes, reserves digits for private use and reserves every other value for future use.
- **Effect:** An undefined code misdescribes the sale or the product measure, so product processing cannot be verified as the test intends.
- **Fix:** Use a listed Service Level and Unit of Measure code that matches the sale and product being tested.
- **Quotes:**
  - ✅ 13.2 Element 87 Service Level, PDF p.410 (13-70), match `exact`: "F Full serve S Self-serve N Mini-serve X Maxi-serve H High-Speed Dispense O Other/Fuel not present. 0-9 Reserved for private use. Other Reserved for future use."
  - ✅ 13.2 Element 106 Unit of Measure, PDF p.420 (13-80), match `exact`: "C Case/Carton G Gallon H Hours I Imperial Gallons K Kilogram L Liter M Charging Minutes (EV) P Pound Q Quart U Unit W Kilowatt per hour (EV) Z Ounce O Other/Unknown unit 0-9 Reserved for private use. Other Reserved for future use."

<a id="req-prd-004"></a>
## REQ-PRD-004 - Product Code is not a valid three-digit Appendix F code

- **Family / type / severity / scope / status:** PRD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared", "omitted"]}`
- **Check:** `product_code_102` - Each product's Product Code must be exactly three digits and not 000.
- **Rule:** Every product entry carries a three-digit Product Code from Appendix F; code 000 is not used.
- **Why:** ATL105 2026-5 defines Product Code as a fixed three-digit element whose valid entries are the Appendix F product codes, where 000 is marked not used.
- **Effect:** The host cannot classify the product, so product checks and the fuel and nonfuel split cannot be exercised.
- **Fix:** Send the Appendix F code that identifies the product sold, as three digits.
- **Quotes:**
  - ✅ 13.2 Element 77 Product Code, PDF p.400 (13-60), match `exact`: "Fixed length of three digits"
  - ✅ Appendix F. Valid Payment Systems Product Codes, PDF p.523 (F-1), match `exact`: "These codes are valid entries for Element No. 77, Product Code, which is part of the Product Data section in Data Segment No. 102, Product Code Data Segment."
  - ✅ Appendix F. Valid Payment Systems Product Codes, PDF p.523 (F-1), match `exact`: "000 Not used."

<a id="req-prd-005"></a>
## REQ-PRD-005 - Quantity does not follow the implied-decimal format

- **Family / type / severity / scope / status:** PRD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared", "omitted"]}`
- **Check:** `implied_decimal_quantity` - Quantity must be 2-9 digits; first digit d (0-3) = assumed decimal places; at least max(1, d) digits must follow.
- **Rule:** Quantity is up to nine digits; the leading digit (0-3) gives the number of assumed decimal places and must be followed by at least one digit and a digit for every assumed decimal position.
- **Why:** ATL105 2026-5 states that the leading number of Quantity is the number of assumed decimal places (maximum three) and that the value must contain a digit for every assumed decimal position.
- **Effect:** The host reads a different quantity or rejects the value, so the product line does not describe the intended sale.
- **Fix:** Write Quantity as the decimal-places digit followed by the quantity digits, within nine digits.
- **Quotes:**
  - ✅ 13.2 Element 81 Quantity, PDF p.402 (13-62), match `exact`: "Variable length of up to nine digits with a maximum of three assumed decimal places"
  - ✅ 13.2 Element 81 Quantity, PDF p.402 (13-62), match `exact`: "The leading number indicates the number of assumed decimal places. There is a maximum number of three assumed decimal places."
  - ✅ 12.3 Product Code Data Segment, PDF p.230 (12-13), match `exact`: "Quantity value must contain a digit for every position of assumed decimal places."

<a id="req-prd-006"></a>
## REQ-PRD-006 - Unit Price does not follow the implied-decimal format

- **Family / type / severity / scope / status:** PRD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared", "omitted"]}`
- **Check:** `implied_decimal_unit_price` - Unit Price must be 2-9 digits; first digit d (0-3) = assumed decimal places; at least max(1, d) digits must follow.
- **Rule:** Unit Price is up to nine digits; the leading digit (0-3) gives the number of assumed decimal places and must be followed by at least one digit and a digit for every assumed decimal position.
- **Why:** ATL105 2026-5 states that the leading number of Unit Price is the number of assumed decimal places (maximum three) and that the value must contain a digit for every assumed decimal position.
- **Effect:** The host reads a different price or rejects the value, so the product line does not describe the intended sale.
- **Fix:** Write Unit Price as the decimal-places digit followed by the price digits, within nine digits.
- **Quotes:**
  - ✅ 13.2 Element 107 Unit Price, PDF p.421 (13-81), match `exact`: "Variable length of up to nine digits with a maximum of three assumed decimal places"
  - ✅ 13.2 Element 107 Unit Price, PDF p.421 (13-81), match `exact`: "The leading number indicates the number of assumed decimal places. There is a maximum number of three assumed decimal places."
  - ✅ 12.3 Product Code Data Segment, PDF p.231 (12-14), match `exact`: "Unit Price value must contain a digit for every position of assumed decimal places."

<a id="req-prd-007"></a>
## REQ-PRD-007 - Product Amount is not a valid amount

- **Family / type / severity / scope / status:** PRD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared", "omitted"]}`
- **Check:** `product_amount_format` - Each Product Amount must be 1-12 digits with value >= 1 (two assumed decimals).
- **Rule:** Every product entry carries a Product Amount of one to twelve digits with two assumed decimal places and a value of at least one.
- **Why:** ATL105 2026-5 defines Product Amount as up to twelve digits with two assumed decimal places and lists 1 to 999999999999 as valid values.
- **Effect:** The host cannot value the product line, so product totals and amount checks cannot be exercised.
- **Fix:** Send the monetary value of each product line in minor units, one to twelve digits, greater than zero.
- **Quotes:**
  - ✅ 13.2 Element 76 Product Amount, PDF p.399 (13-59), match `exact`: "Variable length of up to 12 digits with two assumed decimal places"
  - ✅ 13.2 Element 76 Product Amount, PDF p.399 (13-59), match `exact`: "Valid Codes/Values: 1-999999999999"

<a id="req-prd-008"></a>
## REQ-PRD-008 - Product amounts do not add up to the Standard Message amounts

- **Family / type / severity / scope / status:** PRD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared", "runtime_cancelled"]}`
- **Check:** `product_total_vs_segment_100` - Signed sum of Product Amounts (codes 900-949 subtracted) must equal Fuel Purchase Amount + Nonfuel Amount + Tax Amount + Cash Amount of Segment 100 (empty = 0; all with two assumed decimals). Not judged when a code with unstated sign (600-624, 807-809) is present or any value is non-numeric; findings on stand-in/runtime values are suppressed, except when every runtime-linked amount declares its response source (runtime_substitutions or FLOW_LINK_NEEDS_RUNTIME_VALUE), the amounts of one source carry the same provisional value and cancel out across the two sides: then the remaining delta holds whatever the runtime value is and is reported (value kind runtime_cancelled, pattern delta=N;runtime-values-cancel).
- **Rule:** The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.
- **Why:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.
- **Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.
- **Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.
- **Quotes:**
  - ✅ 12.3 Product Code Data Segment, PDF p.229 (12-12), match `exact`: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)."
  - ✅ 12.3 Product Code Data Segment, PDF p.230 (12-13), match `exact`: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)."
  - ✅ Appendix F. Valid Payment Systems Product Codes, PDF p.543 (F-21), match `exact`: "Negative Codes (Code Nos. 900-949)"
- **Open question:** Appendix B's own example (Tax Amount 97 without a tax product line) does not satisfy this sentence; the normative sentence on p.229 is implemented.

<a id="req-prd-009"></a>
## REQ-PRD-009 - Fuel product amounts do not add up to the Fuel Purchase Amount

- **Family / type / severity / scope / status:** PRD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared"]}`
- **Check:** `fuel_products_vs_fuel_purchase_amount` - When no negative (900-949) or unclassified (600-624, 807-809) codes are present: sum of Product Amounts of fuel codes (001-099, 150-174, 225-249, 300-399) must equal Segment 100 Fuel Purchase Amount (empty = 0).
- **Rule:** Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.
- **Why:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.
- **Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.
- **Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.
- **Quotes:**
  - ✅ 13.2 Element 41 Fuel Purchase Amount, PDF p.385 (13-45), match `exact`: "Identifies the total dollar amount of all fuel sold for this transaction."
  - ✅ 13.2 Element 41 Fuel Purchase Amount, PDF p.385 (13-45), match `exact`: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)."
  - ✅ Appendix F. Valid Payment Systems Product Codes, PDF p.523 (F-1), match `exact`: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)"
- **Open question:** 2026-5 ties Fuel Purchase Amount to the sum of fuel products explicitly only in the discount/coupon sentence; the no-discount case relies on the Element 41 purpose ('total dollar amount of all fuel sold') and Appendix B (fuel 500 = fuel product 500). Please confirm.
- **Open question:** Fuel code set = Appendix F fuel tables 001-099, 150-174, 225-249, 300-399; codes 600-624 and 807-809 are treated as unclassified (rule not judged).

<a id="req-prd-010"></a>
## REQ-PRD-010 - Fuel products are not the first products in the segment

- **Family / type / severity / scope / status:** PRD · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"], "value_kinds": ["literal", "carried", "derived", "undeclared"]}`
- **Check:** `fuel_products_first` - Finding when a fuel product code follows any non-fuel product code; not judged when an unclassified code is present.
- **Rule:** All fuel product codes come before any non-fuel product code in the Product Code Data Segment.
- **Why:** ATL105 2026-5 requires fuel products to always be the first products in the Product Code Data Segment; Appendix F identifies the fuel codes.
- **Effect:** The host may read the wrong product as the primary fuel, so fuel processing is not exercised as described.
- **Fix:** Reorder the product entries so that every fuel product comes first.
- **Quotes:**
  - ✅ 12.3 Product Code Data Segment, PDF p.229 (12-12), match `exact`: "Fuel products must always be the first products in the segment."
  - ✅ Appendix F. Valid Payment Systems Product Codes, PDF p.523 (F-1), match `exact`: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)"

<a id="req-prd-011"></a>
## REQ-PRD-011 - Product Code and Adjusted Product Code segments sent together

- **Family / type / severity / scope / status:** PRD · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["102"]}`
- **Check:** `segments_102_157_exclusive` - Finding when Segment 102 and Segment 157 are both present in one request.
- **Rule:** A request carries either the Product Code Data Segment or the Adjusted Product Code Data Segment, never both.
- **Why:** ATL105 2026-5 states that the two segments are mutually exclusive and that a transaction carrying both is declined.
- **Effect:** The host declines the request, so the test cannot exercise its intended outcome.
- **Fix:** Remove one of the two product segments from the request.
- **Quotes:**
  - ✅ 12.3 Product Code Data Segment, PDF p.229 (12-12), match `exact`: "Note: This segment is mutually exclusive with segment 157 Adjusted Product Code Data. Merchants should send one or the other but never both. If both the segments are sent, the transaction will be declined."

<a id="req-prg-001"></a>
## REQ-PRG-001 - Prompt Code Card Type does not match the card program

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["CREDIT"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `prompt_card_type_matches_program` - Finding when PromptCode CardType is not in program_card_types[BR program].
- **Rule:** Every financial request of a credit card test case must send Card Type 020 (Credit) in positions 2-4 of the Prompt Code.
- **Why:** ATL105 2026-5 says positions 2-4 of a financial Prompt Code are the Card Type from Appendix E, whose financial Prompt Code table lists 020 as Credit.
- **Effect:** The host routes the request as a different card program than the business requirement under test.
- **Fix:** Set the Prompt Code Card Type to the Appendix E code of the program (020 for credit).
- **Quotes:**
  - ✅ Appendix E Valid Card Type Codes, PDF p.521 (E-4), match `exact`: "The following table contains Card Type codes sent by the device to the host as part of the 4-character Prompt Code used in financial transaction processing:"
  - ✅ Appendix E Valid Card Type Codes, PDF p.521 (E-4), match `exact`: "020 Credit Credit"

<a id="req-prg-002"></a>
## REQ-PRG-002 - Transaction type not supported for credit card processing

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["CREDIT"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition', 'business_rule']`
- **Check:** `transaction_type_supported_for_program` - Finding when the Prompt Code TransactionType is not in supported_transaction_types.
- **Rule:** Each financial step of a credit card test case must use a Transaction Type that section 10.1.2 lists as supported for credit (0, 3, 4, 5, 6, 7, 8, B, C, E, S, U, Z).
- **Why:** ATL105 2026-5 section 10.1.2 lists the point-of-sale and customer-activated transactions supported for credit card processing; other Appendix G types, such as Account Verification, are not listed for credit.
- **Effect:** The host does not support the request for a credit card, so the test cannot exercise its intent.
- **Fix:** Use a supported credit transaction type, or move the scenario to a program that supports it.
- **Quotes:**
  - ✅ 10.1.2 Supported Transaction Types, PDF p.83 (10-4), match `exact`: "The following point-of-sale transactions are supported for credit card processing: • Purchase/Capture • Purchase Reversal • Authorization Only • Merchandise Return • Time-out Reversal • Mail/Phone Purchase • Mail/Phone Authorization Only • Mail/Phone Reversal • Void of Merchandise Return • Balance Inquiry • Partial Approval • Authorization Only Reversal"
  - ✅ Appendix G Valid Transaction Type Codes, PDF p.546 (G-2), match `exact`: "A Account Verification Account verification"

<a id="req-prg-003"></a>
## REQ-PRG-003 - Customer-activated flow uses a transaction type not supported for CAT credit

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["CREDIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["*"]}`; negative classes exempt: `['invalid_state_transition', 'business_rule']`
- **Check:** `customer_activated_flow_types` - For steps whose root original has Transaction Type 4 or 5: finding when the step's Transaction Type is not 4, 5, Z or S.
- **Rule:** In a credit flow started by a customer-activated transaction (4 or 5), every step must be a customer-activated Purchase/Capture, Authorization Only, Time-out Reversal or Authorization Only Reversal.
- **Why:** ATL105 2026-5 lists only Purchase/Capture, Authorization Only, Time-out Reversal, Partial Approval and Authorization Only Reversal as customer-activated transactions supported for credit.
- **Effect:** The flow asks the host for a customer-activated transaction it does not support for credit.
- **Fix:** Use only supported customer-activated transaction types in the flow, or model the scenario on a POS device.
- **Quotes:**
  - ✅ 10.1.2 Supported Transaction Types, PDF p.83 (10-4), match `exact`: "Note: The following customer-activated transactions are supported for credit card processing: • Purchase/Capture • Authorization Only • Time-out Reversal • Partial Approval • Authorization Only Reversal"

<a id="req-prg-004"></a>
## REQ-PRG-004 - EMV request sent for a transaction type not supported for EMV

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`; negative classes exempt: `['invalid_state_transition', 'business_rule']`
- **Check:** `emv_request_transaction_type` - Finding when an EMV Financial Transaction Request carries a Transaction Type outside emv_transaction_types (4/5 accepted).
- **Rule:** An EMV Financial Transaction Request may carry only transaction types supported for EMV: Purchase/Capture, Authorization Only, Merchandise Return, Purchase Reversal, Balance Inquiry, Cancellation and Time-out Reversal.
- **Why:** ATL105 2026-5 section 10.14.2.4 lists the transactions supported for EMV card processing; mail/phone transactions, void of merchandise return and account verification are not listed.
- **Effect:** The host does not support the EMV request for that transaction type.
- **Fix:** Send the step as a Financial Transaction Request without EMV data, or use a transaction type supported for EMV.
- **Quotes:**
  - ✅ 10.14.2.4 Supported Transaction Types, PDF p.161 (10-82), match `exact`: "The following point-of-sale transactions are supported for EMV card processing: • Purchase • Purchase/Capture • Authorization Only • Merchandise Return • Purchase Reversal • Balance Inquiry • Cancellation • Time-out Reversal (TOR)"
- **Open question:** Section 10.14.2.4 lists point-of-sale transactions only; customer-activated 4/5 on EMV requests are currently accepted.

<a id="req-prg-005"></a>
## REQ-PRG-005 - Cash back amount sent on a Visa or MasterCard credit transaction

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `td` · **quarantined**
- **Applies to:** `{"programs": ["CREDIT"], "networks": ["VISA", "MASTERCARD"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `no_cash_back_on_credit` - Finding when CashAmount is all digits and greater than zero.
- **Rule:** Visa and MasterCard credit requests must not carry a Cash Amount (cash back).
- **Why:** ATL105 2026-5 defines Cash Amount as the cash back amount of a transaction and states that First Data does not support cashback for Visa or MasterCard credit / Signature Debit transactions.
- **Effect:** The request asks for cash back that is not supported for the card program, so it is not processed as the credit transaction under test.
- **Fix:** Leave Cash Amount empty on Visa and MasterCard credit requests.
- **Quotes:**
  - ✅ 13.2 Element 17 Cash Amount, PDF p.375 (13-35), match `exact`: "Identifies the cash back amount of a transaction."
  - ✅ 10.14.1 Process Overview, PDF p.160 (10-81), match `exact`: "First Data does not support cashback for Visa or MasterCard credit / Signature Debit transactions."
- **Open question:** Duplicate of REQ-PRS-004 (cash back on Visa/MasterCard credit, same quotes, same findings); kept out of the report so the defect is counted once.

<a id="req-prg-006"></a>
## REQ-PRG-006 - Fuel or nonfuel amount longer than 7 digits for a non-Amex card

- **Family / type / severity / scope / status:** PRG · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `amount_length_for_card_type` - Unless the BR network is in eight_digit_networks: finding when FuelPurchaseAmount or NonfuelAmount has more than max_digits characters.
- **Rule:** Fuel Purchase Amount and Nonfuel Amount may have at most 7 digits for every card type other than American Express.
- **Why:** ATL105 2026-5 says a maximum length of 8 bytes is allowed for American Express cards only and 7 bytes for all other card types.
- **Effect:** The amount exceeds the length the host accepts for the card type.
- **Fix:** Use an amount of at most 7 digits, without extra leading zeros, for non-American Express cards.
- **Quotes:**
  - ✅ 13.2 Element 58 Nonfuel Amount, PDF p.393 (13-53), match `exact`: "Note: A maximum length of 8 bytes is allowed for American Express cards only. A maximum length of 7 bytes is allowed for all other card types."
  - ✅ 13.2 Element 41 Fuel Purchase Amount, PDF p.385 (13-45), match `exact`: "Note: A maximum length of 8 bytes is allowed for American Express cards only. A maximum length of 7 bytes is allowed for all other card types."

<a id="req-prg-007"></a>
## REQ-PRG-007 - Transaction type not supported for debit card processing

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["DEBIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `program_transaction_types` - A declared transaction leg uses a transaction type 2026-5 does not list for debit card processing: 6, A, B, C, D, K, L, M, N, Q, T, V.
- **Rule:** Test cases for debit card processing use only the transaction types 2026-5 lists as supported for it.
- **Why:** 2026-5 lists the transaction types supported for debit card processing; the declared legs use a type outside that list.
- **Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.
- **Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).
- **Quotes:**
  - ✅ 10.2.2 Supported Transaction Types, PDF p.97 (10-18), match `exact`: "The following point-of-sale transactions are supported for debit card processing:"
  - ✅ 10.2.2 Supported Transaction Types, PDF p.97 (10-18), match `exact`: "The following customer-activated transactions are supported for debit card processing:"

<a id="req-prg-008"></a>
## REQ-PRG-008 - Time-out reversal of a debit completion

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["DEBIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `debit_tor_of_completion` - A debit test case must not time-out reverse a debit Completion.
- **Rule:** Debit test cases do not send a Time-out Reversal for a debit Completion.
- **Why:** 2026-5 notes that a Time-out Reversal for a debit Completion transaction is not supported.
- **Effect:** The flow tests a transaction the platform does not support; its outcome cannot be verified.
- **Fix:** Remove the time-out reversal leg after the completion (or redesign as a negative test).
- **Quotes:**
  - ✅ 10.2.2 Supported Transaction Types, PDF p.97 (10-18), match `exact`: "Note: Time-out Reversal for debit Completion transaction is not supported."

<a id="req-prg-009"></a>
## REQ-PRG-009 - Transaction type not supported for EBT processing

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["EBT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `program_transaction_types` - A declared transaction leg uses a transaction type 2026-5 does not list for EBT processing: 3, 4, 5, 6, A, B, C, D, K, L, M, N, Q, S, T, V.
- **Rule:** Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.
- **Why:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.
- **Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.
- **Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).
- **Quotes:**
  - ✅ 10.5.3 Supported Transaction Types, PDF p.114 (10-35), match `exact`: "The following transaction types are supported for EBT processing:"

<a id="req-prg-010"></a>
## REQ-PRG-010 - Transaction type not supported for PINless POS Debit card processing

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["PINLESS_DEBIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `program_transaction_types` - A declared transaction leg uses a transaction type 2026-5 does not list for PINless POS Debit card processing: 3, 4, 5, 8, A, B, C, D, E, K, L, M, N, Q, S, T, U, V.
- **Rule:** Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.
- **Why:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.
- **Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.
- **Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).
- **Quotes:**
  - ✅ 10.3.2 Supported Transaction Types, PDF p.106 (10-27), match `exact`: "The following point-of-sale transactions are supported for PINless POS Debit card processing:"

<a id="req-prg-011"></a>
## REQ-PRG-011 - PINless POS Debit test case requests cash back

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["PINLESS_DEBIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `program_no_cash_back` - PINless POS Debit excludes transactions with cash back: no step requests a Cash Amount.
- **Rule:** PINless POS Debit test cases send no Cash Amount.
- **Why:** 2026-5 excludes transactions with cashback from PINless POS Debit.
- **Effect:** Every such request is a transaction the PINless program excludes, so the test cannot pass as designed.
- **Fix:** Leave Cash Amount empty in PINless POS Debit test cases (or design a negative test expecting the exclusion).
- **Quotes:**
  - ✅ 10.3.2 Supported Transaction Types, PDF p.106 (10-27), match `exact`: "The following exclusions are applicable for PINless POS Debit transactions:"
  - ✅ 10.3.2 Supported Transaction Types, PDF p.106 (10-27), match `exact`: "Transactions with cashback"

<a id="req-prg-012"></a>
## REQ-PRG-012 - Transaction type not supported for Signature Debit card processing

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["SIGNATURE_DEBIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `program_transaction_types` - A declared transaction leg uses a transaction type 2026-5 does not list for Signature Debit card processing: 6, 7, A, B, C, D, E, K, L, M, N, Q, T, U, V.
- **Rule:** Test cases for Signature Debit card processing use only the transaction types 2026-5 lists as supported for it.
- **Why:** 2026-5 lists the transaction types supported for Signature Debit card processing; the declared legs use a type outside that list.
- **Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.
- **Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).
- **Quotes:**
  - ✅ 10.4.2 Supported Transaction Types, PDF p.108 (10-29), match `exact`: "The following point-of-sale transactions are supported for Signature Debit card processing:"
  - ✅ 10.4.3 Restrictions for Processing STAR Single and Dual Message, PDF p.108 (10-29), match `exact`: "Recharge, Activate, or Inquiry transactions are not supported"

<a id="req-prg-013"></a>
## REQ-PRG-013 - Signature Debit test case requests cash back

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["SIGNATURE_DEBIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `program_no_cash_back` - STAR Signature Debit does not support cash back: no step requests a Cash Amount.
- **Rule:** STAR Signature Debit test cases send no Cash Amount.
- **Why:** 2026-5 lists 'Cash back is not supported' among the restrictions for STAR Signature Debit processing.
- **Effect:** Every such request is a transaction the program does not support, so the test cannot pass as designed.
- **Fix:** Leave Cash Amount empty in Signature Debit test cases (or design a negative test expecting the restriction).
- **Quotes:**
  - ✅ 10.4.3 Restrictions for Processing STAR Single and Dual Message, PDF p.108 (10-29), match `exact`: "Cash back is not supported"

<a id="req-prg-014"></a>
## REQ-PRG-014 - Transaction type not supported for stored value card processing

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["STORED_VALUE"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `program_transaction_types` - A declared transaction leg uses a transaction type 2026-5 does not list for stored value card processing: 6, A, B, C, D, T, U, V.
- **Rule:** Test cases for stored value card processing use only the transaction types 2026-5 lists as supported for it.
- **Why:** 2026-5 lists the transaction types supported for stored value card processing; the declared legs use a type outside that list.
- **Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.
- **Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).
- **Quotes:**
  - ✅ 10.7.3 Supported Transaction Types, PDF p.128 (10-49), match `exact`: "The following point-of-sale transactions are supported for SVC processing:"
  - ✅ 10.7.3 Supported Transaction Types, PDF p.128 (10-49), match `exact`: "The following customer-activated transactions are supported for SVC processing:"

<a id="req-prg-015"></a>
## REQ-PRG-015 - Transaction type not supported for check processing (Purchase only)

- **Family / type / severity / scope / status:** PRG · Test design defect · High · `tc` · **proposed**
- **Applies to:** `{"programs": ["CHECK"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`; negative classes exempt: `['*']`
- **Check:** `program_transaction_types` - A declared transaction leg uses a transaction type 2026-5 does not list for check processing (Purchase only): 3, 4, 5, 6, 7, 8, A, B, C, D, E, K, L, M, N, Q, S, T, U, V, Z.
- **Rule:** Test cases for check processing (Purchase only) use only the transaction types 2026-5 lists as supported for it.
- **Why:** 2026-5 lists the transaction types supported for check processing (Purchase only); the declared legs use a type outside that list.
- **Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.
- **Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).
- **Quotes:**
  - ✅ 10.8.2 Supported Transaction Types, PDF p.132 (10-53), match `exact`: "The following transaction is supported for check processing:"
  - ✅ 12.12 ECA/ TeleCheck Data Segment, PDF p.249 (12-32), match `exact`: "This data element must be present in all Void transaction requests."

<a id="req-prg-016"></a>
## REQ-PRG-016 - Loyalty card information sent on a transaction type that cannot carry it

- **Family / type / severity / scope / status:** PRG · Test design defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `loyalty_on_transaction_type` - Loyalty card information (Segment 108) may be sent only on Purchase/Capture, Purchase Reversal and Time-out Reversal (and loyalty functions V/D).
- **Rule:** The Loyalty Card Data Segment accompanies only Purchase/Capture, Purchase Reversal and Time-out Reversal requests (besides the loyalty functions themselves).
- **Why:** 2026-5 lists Purchase/Capture, Purchase Reversal and Time-out Reversal as the point-of-sale transactions that can include loyalty card information.
- **Effect:** The loyalty data travels on a transaction that cannot carry it, so the loyalty behaviour under test is undefined.
- **Fix:** Remove the loyalty segment from these steps or use a supported transaction type.
- **Quotes:**
  - ✅ 10.9.2 Supported Transaction Types, PDF p.135 (10-56), match `exact`: "The following point-of-sale transactions can include loyalty card information:"

<a id="req-prs-002"></a>
## REQ-PRS-002 - Approval Number sent on an original purchase request

- **Family / type / severity / scope / status:** PRS · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["100"], "value_kinds": ["literal", "stand_in", "derived", "undeclared"]}`
- **Check:** `approval_number_on_original_purchase` - Prompt Code Transaction Type is a purchase type (0, 4 or 6) and the step is not a capture/completion (role does not contain 'complet'/'capture' and the Approval Number is not linked from a prior response or step). Finding when Approval Number is populated.
- **Rule:** An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.
- **Why:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.
- **Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.
- **Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.
- **Quotes:**
  - ✅ 13.2 Element 5 Approval Number, PDF p.368 (13-28), match `exact`: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization."
  - ✅ Appendix G Valid Transaction Type Codes, PDF p.545 (G-1), match `exact`: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- **Open question:** Approval Number on original Authorization Only, Return, Balance Inquiry and Account Verification requests is also populated in the pilot, but 2026-5 states no consequence for those types, so they are not flagged.

<a id="req-prs-003"></a>
## REQ-PRS-003 - Local Date and Local Time sent on a transaction that is not a capture

- **Family / type / severity / scope / status:** PRS · Test data defect · Medium · `td` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["100"], "value_kinds": ["literal", "stand_in", "carried", "derived", "runtime_link", "undeclared"]}`
- **Check:** `local_datetime_only_on_capture` - Finding when Local Date and Local Time is populated and the step is none of: a capture/completion (role contains 'complet'/'capture', or purchase type with Approval Number linked from a prior response/step), a Time-out Reversal (Transaction Type Z), or a debit Cancellation (Transaction Type S with debit card type 011/012/013).
- **Rule:** Local Date and Local Time is sent only on POS and customer-activated capture (completion) transactions, debit cancellations and time-out reversals; other requests must leave it empty.
- **Why:** 2026-5 says the local date and time of the preauthorized transaction is only sent in a POS and CAT Capture transaction, and should also be sent for debit cancellations and time-out reversals.
- **Effect:** Original purchases, authorizations, returns, reversals and cancellations carry a preauthorization timestamp that does not exist, so the request does not match the transaction it claims to be.
- **Fix:** Leave Local Date and Local Time empty (keep its Field Separator) unless the step is a capture of a prior authorization, a debit cancellation or a time-out reversal.
- **Quotes:**
  - ✅ 13.2 Element 49 Local Date and Local Time, PDF p.388 (13-48), match `exact`: "The local date and local time is only sent in a POS and CAT Capture transaction."
  - ✅ 13.2 Element 49 Local Date and Local Time, PDF p.388 (13-48), match `exact`: "Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions."
  - ✅ 12.1 Standard Message Data Segment, PDF p.225 (12-8), match `exact`: "Identifies the local date and local time of the preauthorized transaction."
- **Open question:** Mail/Phone completions (Transaction Type 6 used as completion) are treated as captures and not flagged; confirm whether 'POS and CAT Capture' excludes them.
- **Open question:** Broader reading of Element 49 than REQ-LIF-015: it also flags new purchase requests (type 0/4) that are not completions of a preauthorized transaction (~300 more steps). REQ-LIF-015 runs the unambiguous part (auth-only, returns, balance inquiries, credit cancellations, purchase reversals). Decide whether a new POS/CAT purchase counts as a 'POS and CAT Capture transaction' (PDF p.388).

<a id="req-prs-004"></a>
## REQ-PRS-004 - Cash back amount sent on a Visa or MasterCard credit transaction

- **Family / type / severity / scope / status:** PRS · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["MASTERCARD", "VISA"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["100"], "value_kinds": ["literal", "stand_in", "carried", "derived", "runtime_link", "undeclared"]}`
- **Check:** `cash_back_on_visa_mc_credit` - BR network is VISA or MASTERCARD and the Prompt Code Card Type is 020 (Credit). Finding when Cash Amount is populated.
- **Rule:** Visa and MasterCard credit (card type 020) requests must not carry a Cash Amount, because cash back is not supported for these transactions.
- **Why:** 2026-5 defines Cash Amount as the cash back amount and states that cash back is not supported for Visa or MasterCard credit and signature debit transactions.
- **Effect:** The request asks for an unsupported cash-back credit transaction and its total differs from the intended amount, so the intended credit transaction cannot be exercised as designed.
- **Fix:** Leave Cash Amount empty (keep its Field Separator) on Visa and MasterCard credit requests.
- **Quotes:**
  - ✅ 10.14.1 Process Overview, PDF p.160 (10-81), match `exact`: "First Data does not support cashback for Visa or MasterCard credit / Signature Debit transactions."
  - ✅ 13.2 Element 17 Cash Amount, PDF p.375 (13-35), match `exact`: "Identifies the cash back amount of a transaction."
- **Open question:** The sentence sits in the EMV / Common AID overview (10.14.1) but is worded without conditions; it is applied to all entry modes.

<a id="req-prs-005"></a>
## REQ-PRS-005 - Fuel purchase amount sent on a non-fuel transaction

- **Family / type / severity / scope / status:** PRS · Test data defect · Medium · `td` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["100"]}`
- **Check:** `fuel_amount_on_non_fuel` - Fuel Purchase Amount populated while the TC merchant is not a fuel merchant and no fuel product code is in Segment 102.
- **Rule:** Fuel Purchase Amount identifies fuel sold and is included on transactions with fuel sales; a non-fuel transaction should leave it empty.
- **Why:** 2026-5 defines the element as the total dollar amount of all fuel sold and includes it on transactions with fuel sales.
- **Effect:** The request claims a fuel sale that the test context does not have and inflates the transaction total.
- **Fix:** Leave Fuel Purchase Amount empty on non-fuel transactions.
- **Quotes:**
  - ✅ 13.2 Element 41 Fuel Purchase Amount, PDF p.385 (13-45), match `exact`: "Identifies the total dollar amount of all fuel sold for this transaction."
  - ✅ 13.2 Element 41 Fuel Purchase Amount, PDF p.385 (13-45), match `exact`: "Included on any transactions with fuel sales."
- **Open question:** Quarantined: not yet run on pilot examples; relies on the TC merchant fuel capability to identify non-fuel transactions.

<a id="req-prs-006"></a>
## REQ-PRS-006 - Token PAN Suffix is sent in the request although the authorizer returns it

- **Family / type / severity / scope / status:** PRS · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `token_pan_suffix_in_request` - Token PAN Suffix (Element 197) of Segment 123 must be empty in a request; the authorizer returns it.
- **Rule:** Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.
- **Why:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.
- **Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.
- **Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).
- **Quotes:**
  - ✅ 12.19 NFC Payment Tokenization Data Segment, PDF p.267 (12-50), match `exact`: "The Token PAN suffix is returned in the response, if supplied by the authorizer."
  - ✅ 13.2 Element 197 Token PAN Suffix, PDF p.483 (13-143), match `exact`: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions"

<a id="req-prs-007"></a>
## REQ-PRS-007 - Loyalty Program ID missing from the Loyalty Card Data Segment

- **Family / type / severity / scope / status:** PRS · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `loyalty_program_id_required` - Loyalty Program ID (Element 138) must be present in the Loyalty Card Data Segment.
- **Rule:** Every Loyalty Card Data Segment carries the loyalty card's program ID (up to 6 digits).
- **Why:** 2026-5 marks Loyalty Program ID as required on all loyalty card transactions.
- **Effect:** The host cannot identify the loyalty program; a negative test targeting another field fails for this unintended reason.
- **Fix:** Send the loyalty program ID; keep only the declared negative target wrong.
- **Quotes:**
  - ✅ 13.2 Element 138 Loyalty Program ID, PDF p.446 (13-106), match `exact`: "Identifies the loyalty card’s program ID."
  - ✅ 13.2 Element 138 Loyalty Program ID, PDF p.446 (13-106), match `exact`: "Required on all loyalty card transactions."

<a id="req-prs-008"></a>
## REQ-PRS-008 - Loyalty Expiration Date is populated although it is reserved for future use

- **Family / type / severity / scope / status:** PRS · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `loyalty_expiration_reserved` - Expiration Date (Element 146) of Segment 108 is reserved for future use: it must be empty.
- **Rule:** Field 11 (Expiration Date) of the Loyalty Card Data Segment is reserved for future use and is sent empty.
- **Why:** 2026-5 notes that this data element is reserved for future use; when populated it would be MMYY, but the values sent are not valid MMYY dates.
- **Effect:** The request carries data the host does not expect, with invalid month values.
- **Fix:** Leave Expiration Date empty (keep its Field Separator).
- **Quotes:**
  - ✅ 12.7 Loyalty Card Data Segment, PDF p.239 (12-22), match `exact`: "This data element is reserved for future use."
  - ✅ 13.2 Element 146 Expiration Date, PDF p.449 (13-109), match `exact`: "Variable length of 4 digits (MMYY)"

<a id="req-prs-009"></a>
## REQ-PRS-009 - Check Account Number does not carry the check's MICR data

- **Family / type / severity / scope / status:** PRS · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `check_account_number_micr` - For check services the Segment 100 Account Number carries the check's MICR data (up to 23 bytes) or the driver's license.
- **Rule:** In a check transaction the Account Number holds the MICR data (up to 23 bytes) or, where the service requires it, the driver's license number.
- **Why:** 2026-5 states that all MICR data up to 23 bytes is included in Account Number and that MICR Data is also included in Account Number of Segment 100.
- **Effect:** The host verifies the check against a number unrelated to the MICR line, so the check authorization cannot be performed as designed.
- **Fix:** Put the check's MICR data (first 23 bytes) - or the driver's license number where the service requires it - in Account Number.
- **Quotes:**
  - ✅ 13.2 Element 2 Account Number, PDF p.366 (13-26), match `exact`: "All MICR data (scanned or manually entered) up to 23 bytes are included in this field."
  - ✅ 13.2 Element 122 MICR Data, PDF p.441 (13-101), match `exact`: "MICR Data is also included in Account Number (Element No. 2) of the Standard Message Data Segment (Segment No. 100)."

<a id="req-prs-010"></a>
## REQ-PRS-010 - Manually keyed check is sent without its Check Number

- **Family / type / severity / scope / status:** PRS · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `manual_check_number` - A manually keyed check (POS Entry Mode 01) must carry the Check Number (Element 127).
- **Rule:** When check data is keyed (PAN Entry Mode 01), Field 8 Check Number is required.
- **Why:** 2026-5 marks Check Number as required for manually keyed check data.
- **Effect:** The check cannot be identified by the check service, so the keyed check test does not exercise a valid request.
- **Fix:** Send the check number (up to 8 characters) on manually keyed check requests.
- **Quotes:**
  - ✅ 12.9 Check Data Segment, PDF p.244 (12-27), match `exact`: "Identifies the check number.  Required for manually keyed check data."

<a id="req-prs-011"></a>
## REQ-PRS-011 - Manually entered check lacks the driver's license data its check processor requires

- **Family / type / severity / scope / status:** PRS · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["CERTEGY", "ECA_TELECHECK_SERVICE"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `manual_check_identity` - Manual check entry: Certegy needs driver's license, alphabetical State Code and date of birth; ECA/TeleCheck needs driver's license and State Code.
- **Rule:** For manual check entry, Certegy requires driver's license, alphabetical State Code and date of birth; ECA/TeleCheck requires driver's license and State Code.
- **Why:** 2026-5 section 10.8.1.2 lists these identification fields as required by the named check processors when manual data entry is used.
- **Effect:** The check processor cannot identify the check writer, so the manual check test does not send a processable request.
- **Fix:** Populate Driver's License, State Code (and Date of Birth for Certegy) in the Check Data Segment for manual entries.
- **Quotes:**
  - ✅ 10.8.1.2 Manual Entry Requirements, PDF p.132 (10-53), match `exact`: "The following check processor requires driver’s license data, the alphabetical State Code (See Appendix D, Valid State Codes), and date of birth for check processing when manual data entry is used:"
  - ✅ 10.8.1.2 Manual Entry Requirements, PDF p.132 (10-53), match `exact`: "Certegy (Formerly Telecredit)"
  - ✅ 10.8.1.2 Manual Entry Requirements, PDF p.132 (10-53), match `exact`: "The following check processors require driver’s license data and the alphabetical State Code (See Appendix D, Valid State Codes), for check processing when manual data entry is used:"

<a id="req-prs-012"></a>
## REQ-PRS-012 - ECA/TeleCheck void request is sent without the original Trace ID

- **Family / type / severity / scope / status:** PRS · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `eca_void_trace_id` - An ECA/TeleCheck void (Transaction Type 8 or C) must carry the ECA/TeleCheck Trace ID of the original.
- **Rule:** Every ECA/TeleCheck void request carries the trace ID of the original ECA/TeleCheck transaction.
- **Why:** 2026-5 states that ECA/TeleCheck Trace ID must be present in all Void transaction requests; Transaction Type 8 is the purchase reversal/void.
- **Effect:** The check service cannot find the transaction to void, so the void is declined or voids the wrong item.
- **Fix:** Carry the original transaction's ECA/TeleCheck Trace ID (runtime link) into the void.
- **Quotes:**
  - ✅ 12.12 ECA/ TeleCheck Data Segment, PDF p.249 (12-32), match `exact`: "Identifies the trace ID of the original ECA/ TeleCheck® transaction."
  - ✅ 12.12 ECA/ TeleCheck Data Segment, PDF p.249 (12-32), match `exact`: "This data element must be present in all Void transaction requests."
  - ✅ Appendix G Valid Transaction Type Codes, PDF p.546 (G-2), match `exact`: "Purchase reversal/void"

<a id="req-prs-013"></a>
## REQ-PRS-013 - Fleet card request is sent without the Fleet Data Segment

- **Family / type / severity / scope / status:** PRS · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["FLEET"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `fleet_segment_required` - Every fleet card Financial Transaction request carries the Fleet Data Segment (101).
- **Rule:** A fleet card financial transaction request includes Data Segment No. 101.
- **Why:** 2026-5 states that the Fleet Data Segment is included in all fleet card transaction requests.
- **Effect:** The fleet prompts are missing, so the request does not represent a fleet transaction; a negative test targeting another field fails for this unintended reason.
- **Fix:** Include the Fleet Data Segment; keep only the declared negative target wrong.
- **Quotes:**
  - ✅ 12.2 Fleet Data Segment, PDF p.226 (12-9), match `exact`: "The Fleet Data Segment is included in all fleet card transaction requests."

<a id="req-tot-001"></a>
## REQ-TOT-001 - Totals Data Segment length does not match its content

- **Family / type / severity / scope / status:** TOT · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "derived", "carried", "undeclared"]}`
- **Check:** `segment_length_105` - Expected = len(Fields 1-14 values, Segment Length counted as 3) + 14 Field Separators + len(Card Label + Card Type Total Count + Card Type Total Amount) of every category total (no separators). Finding when Segment Length is not this number as 3 zero-padded digits.
- **Rule:** Segment Length of the Totals Data Segment counts all data elements, the fourteen Field Separators after Fields 1-14 (also for empty fields) and the category totals without separators.
- **Why:** ATL105 2026-5 defines Segment Length as the segment length including Segment Type and Field Separators, puts a separator after each of Fields 1-14 even when empty, and sends Fields 15-17 without separators.
- **Effect:** A wrong Segment Length makes the host mis-parse the totals data, so the totals request fails on format.
- **Fix:** Recompute Segment Length from the values in the segment with the counting rule above and write it as three digits.
- **Quotes:**
  - ✅ 12.6 Totals Data Segment, PDF p.235 (12-18), match `exact`: "Identifies the data segment's length, including Segment Type's length and Field Separators."
  - ✅ 12.6 Totals Data Segment, PDF p.235 (12-18), match `exact`: "Field Nos. 1-14 are separated by Field Separators, with a Field Separator following Field No. 14. When a field is not populated, still send the Field Separator. Field Nos. 15-17 are not separated by Field Separators."
  - ✅ 13.2 Element 84 Segment Length, PDF p.406 (13-66), match `exact`: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements."
- **Open question:** Pilot match rates over all Segment 105 files: (A, implemented) 14 separators, none in the category section = 84/84; (B) plus a closing separator after the category section = 30/84; (C) 13 separators = 0/84; (D) separators between category fields = 30/84. Please approve A.

<a id="req-tot-002"></a>
## REQ-TOT-002 - Totals Request does not carry exactly the Totals Data Segment

- **Family / type / severity / scope / status:** TOT · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Totals Request"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `totals_request_composition` - For message 'Totals Request': Segment 105 must be present, no other segment (e.g. Segment 100) may be present, and Number of Segments must be 01.
- **Rule:** A Totals Request carries the Totals Data Segment as its only segment, no Standard Message Data Segment, and Number of Segments 01.
- **Why:** ATL105 2026-5 states that Totals Request messages contain the Totals Data Segment, do not contain the Standard Message Data Segment, and have the fixed Number of Segments 01.
- **Effect:** The host cannot parse the message as a Totals Request, so the totals test is not exercised.
- **Fix:** Send only the Totals Data Segment and set Number of Segments to 01.
- **Quotes:**
  - ✅ 11.4.1.1 Totals Request, PDF p.178 (11-15), match `exact`: "Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]."
  - ✅ 11.4.1.1 Totals Request, PDF p.179 (11-16), match `exact`: "All Totals Request messages contain the following segment in Field No. 3."
  - ✅ 11.4.1.1 Totals Request, PDF p.179 (11-16), match `exact`: "2 63 Number of Segments 2 R Identifies the number of BUYPASS-defined segments included in the message. Fixed value: 01"

<a id="req-tot-003"></a>
## REQ-TOT-003 - Totals Prompt Code is not the fixed value

- **Family / type / severity / scope / status:** TOT · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_prompt_code` - Totals Data Segment Prompt Code must be exactly 990.
- **Rule:** The Prompt Code of the Totals Data Segment is the fixed totals value.
- **Why:** ATL105 2026-5 gives the Totals Data Segment Prompt Code a fixed value that identifies the format of the requested totals.
- **Effect:** The host cannot identify the totals format, so the totals request is not exercised.
- **Fix:** Set the Totals Data Segment Prompt Code to the fixed value.
- **Quotes:**
  - ✅ 12.6 Totals Data Segment, PDF p.235 (12-18), match `exact`: "Identifies the format type for the requested totals. Fixed value: 990"

<a id="req-tot-004"></a>
## REQ-TOT-004 - Totals Information Byte is not single- or multimessage

- **Family / type / severity / scope / status:** TOT · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_information_byte` - Information Byte of Segment 105 must be 0 (single-message) or 1 (multimessage).
- **Rule:** The Information Byte of the Totals Data Segment is the single-message or the multimessage code.
- **Why:** ATL105 2026-5 defines the totals Information Byte as indicating a single-message or multimessage request and lists the codes for both.
- **Effect:** The host cannot tell how the session continues, so the totals exchange may not run as intended.
- **Fix:** Set the Information Byte to the single-message or multimessage code.
- **Quotes:**
  - ✅ 12.6 Totals Data Segment, PDF p.235 (12-18), match `exact`: "Indicates whether the request is a single-message request or a multimessage request."
  - ✅ 13.2 Element 44 Information Byte, PDF p.386 (13-46), match `exact`: "0 Single-message transmission 1 Multimessage transmission"

<a id="req-tot-005"></a>
## REQ-TOT-005 - Hardware, software or firmware version missing or wrong length

- **Family / type / severity / scope / status:** TOT · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_version_fields` - Hardware Version (4 or 8), Software Version (8) and Firmware Version (8) must be populated, alphanumeric, left-justified and space-filled to the fixed length.
- **Rule:** A Totals Request carries Hardware Version (four or eight characters), Software Version and Firmware Version (eight characters each) as alphanumeric values.
- **Why:** ATL105 2026-5 makes the three version elements required for Totals Requests and defines them as fixed-length alphanumeric values.
- **Effect:** A missing or mis-sized version field shifts the totals data and the request can be rejected.
- **Fix:** Populate the three version fields with alphanumeric values of the fixed lengths.
- **Quotes:**
  - ✅ 13.2 Element 43 Hardware Version, PDF p.386 (13-46), match `exact`: "Fixed length of four or eight alphanumeric characters Purpose: Identifies the device's hardware version. Processing Rules: Required for Totals Requests, Table Load Request, and TransArmor PKI Encryption and Tokenization Load Request."
  - ✅ 13.2 Element 96 Software Version, PDF p.414 (13-74), match `exact`: "Fixed length of eight alphanumeric characters Purpose: Identifies the device's software version at the customer location. Processing Rules: Required for Totals Request, Table Load Request, and TransArmor PKI Encryption and Tokenization Load Request."
  - ✅ 13.2 Element 39 Firmware Version, PDF p.384 (13-44), match `exact`: "Fixed length of eight alphanumeric characters Purpose: Identifies the device's firmware version at the customer location. Processing Rules: Required for Totals Requests, Table Load Request, and TransArmor PKI Encryption and Tokenization Load Request."

<a id="req-tot-006"></a>
## REQ-TOT-006 - Totals Date is not a valid totals code or date

- **Family / type / severity / scope / status:** TOT · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_date` - Totals Date must be six digits and either one of the request codes or a valid calendar date MMDDYY.
- **Rule:** Totals Date is six digits: a settlement date in MMDDYY form or one of the documented totals request codes.
- **Why:** ATL105 2026-5 defines Totals Date as six digits and lists the request values: a settlement date or a code for shift, current, recent or reset totals.
- **Effect:** The host cannot tell which totals are requested, so the totals test is not exercised.
- **Fix:** Use a documented totals code or a valid settlement date that matches the totals the test requests.
- **Quotes:**
  - ✅ 13.2 Element 105 Totals Date, PDF p.419 (13-79), match `exact`: "Fixed length of six digits"
  - ✅ 13.2 Element 105 Totals Date, PDF p.419 (13-79), match `exact`: "MMDDYY YYMMDD Identifies a request for totals for a specified settlement date. 111111 111111 Identifies a request for totals for the period of time since the last 999999 code was used. 222222 YYMMDD Identifies a request for totals for the current settlement date; ends the current settlement date; and rolls the date to the next settlement date. 333333 YYMMDD Identifies a request for totals for the most recent date with activity. 444444 YYMMDD Identifies a request for totals for the second most recent date with activity. 555555 YYMMDD Identifies a request for totals for the third most recent date with activity. 999999 999999 Identifies a request to clear all totals since the last 999999 code was used."

<a id="req-tot-007"></a>
## REQ-TOT-007 - Totals amount or count field has the wrong fixed format

- **Family / type / severity / scope / status:** TOT · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_amount_count_formats` - Grand Total must be 8 digits; for every category total present: Card Type Total Count 5 digits 00001-99999 and Card Type Total Amount 8 digits.
- **Rule:** Grand Total and every Card Type Total Amount are eight digits; every Card Type Total Count is five digits from 00001.
- **Why:** ATL105 2026-5 defines Grand Total and Card Type Total Amount as fixed eight-digit amounts and Card Type Total Count as five digits starting at 00001.
- **Effect:** The category totals have no separators, so a wrong length shifts every following total and the host mis-reads the totals.
- **Fix:** Write the totals with their fixed lengths, zero-filled on the left, and send a category only when its count is at least one.
- **Quotes:**
  - ✅ 13.2 Element 42 Grand Total, PDF p.386 (13-46), match `exact`: "Fixed length of eight digits with two assumed decimal places"
  - ✅ 13.2 Element 15 Card Type Total Amount, PDF p.374 (13-34), match `exact`: "Fixed length of eight digits with two assumed decimal places"
  - ✅ 13.2 Element 16 Card Type Total Count, PDF p.375 (13-35), match `exact`: "Valid Codes/Values: 00001-99999"

<a id="req-tot-008"></a>
## REQ-TOT-008 - Card Label is not a listed code of four characters

- **Family / type / severity / scope / status:** TOT · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_card_label` - Each Card Label must be a listed code, left-aligned and space-filled to exactly 4 characters. Stand-in values (e.g. awaiting_client_value when the DEV could not choose a label) are judged too: the listed codes are the element's format.
- **Rule:** Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.
- **Why:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.
- **Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.
- **Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.
- **Quotes:**
  - ✅ 13.2 Element 13 Card Label, PDF p.372 (13-32), match `exact`: "Fixed length of four alphanumeric characters; left-aligned and space-filled"
  - ✅ 12.6 Totals Data Segment, PDF p.237 (12-20), match `loose`: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)"
- **Open question:** Card Label values declared as awaiting-client stand-ins are readiness and are not judged (2026-12-13 review).

<a id="req-tot-009"></a>
## REQ-TOT-009 - Totals Currency Code is not a valid Appendix L code

- **Family / type / severity / scope / status:** TOT · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "carried", "derived", "undeclared"]}`
- **Check:** `totals_currency_code` - Currency Code is optional; when populated it must be three digits listed in Appendix L (codes extracted from 2026-5 pp.674-682).
- **Rule:** When the optional Currency Code of the Totals Data Segment is populated, it is a three-digit code listed in Appendix L.
- **Why:** ATL105 2026-5 defines Currency Code as three digits whose valid values are listed in Appendix L.
- **Effect:** An unlisted currency misdescribes the totals; the request no longer matches a documented configuration.
- **Fix:** Send a three-digit Appendix L currency code that matches the merchant, or leave the optional field empty.
- **Quotes:**
  - ✅ 13.2 Element 20 Currency Code, PDF p.376 (13-36), match `exact`: "Fixed length of three digits"
  - ✅ 13.2 Element 20 Currency Code, PDF p.376 (13-36), match `exact`: "Please see Appendix L. Valid Currency Codes."
  - ✅ 12.6 Totals Data Segment, PDF p.236 (12-19), match `exact`: "13 20 Currency Code 3 O Identifies the transaction's currency type according to country."

<a id="req-tot-010"></a>
## REQ-TOT-010 - Totals Request is sent without the merchant password

- **Family / type / severity / scope / status:** TOT · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_password_required` - Password must be populated in every Totals Data Segment; when populated it must be digits right-aligned with leading spaces to 6 characters.
- **Rule:** Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.
- **Why:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.
- **Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.
- **Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.
- **Quotes:**
  - ✅ 13.2 Element 65 Password, PDF p.396 (13-56), match `exact`: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces."
  - ✅ 9.3 Host Totals, PDF p.77 (9-13), match `exact`: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load."
  - ✅ 12.6 Totals Data Segment, PDF p.235 (12-18), match `exact`: "7 65 Password 6 C Identifies the end-of-day function's password."
- **Open question:** The Segment 105 table marks Password 'C' (conditional) while Element 65 says it is required for totals requests; the rule implements Element 65 because Segment 105 is used only by Totals Requests. Please confirm.

<a id="req-tot-011"></a>
## REQ-TOT-011 - Employee Number is not four digits

- **Family / type / severity / scope / status:** TOT · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_employee_number_format` - Employee Number is conditional; when populated it must be exactly four digits.
- **Rule:** When the Employee Number of the Totals Data Segment is populated, it is exactly four digits.
- **Why:** ATL105 2026-5 defines Employee Number as a fixed four-digit element and gives a default value for merchants without employee numbers.
- **Effect:** A mis-sized Employee Number breaks the totals field layout and the request can be rejected.
- **Fix:** Send a four-digit Employee Number, using the documented default when no employee numbers are assigned.
- **Quotes:**
  - ✅ 13.2 Element 32 Employee Number, PDF p.381 (13-41), match `exact`: "Fixed length of four digits"
  - ✅ 13.2 Element 32 Employee Number, PDF p.381 (13-41), match `exact`: "Note: Use 1111 if no employee numbers are assigned."
  - ✅ 12.6 Totals Data Segment, PDF p.235 (12-18), match `exact`: "6 32 Employee Number 4 C Identifies a BUYPASS customer's employee."
- **Open question:** Whether Employee Number must always be sent (default 1111) is not stated; the segment table marks it 'C' without a condition. Presence is not checked.

<a id="req-tot-012"></a>
## REQ-TOT-012 - Category totals repeated or out of the documented order

- **Family / type / severity / scope / status:** TOT · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_category_order` - Category totals must follow the documented card-type order and each Card Label may appear at most once.
- **Rule:** Each card-type category total is sent at most once and in the documented card-type order.
- **Why:** ATL105 2026-5 sends the category totals once per card type, in the order shown, and only when data occurs for that card type.
- **Effect:** The host reads the buckets in the documented order; duplicates or reordering assign totals to the wrong bucket.
- **Fix:** Send each bucket once, in the documented order, and only buckets that have data.
- **Quotes:**
  - ✅ 12.6 Totals Data Segment, PDF p.237 (12-20), match `exact`: "Field Nos. 15-17 are sent up to a maximum of 18 times-once for each of the following card types-in the order shown and only when data occurs for a card type."
  - ✅ 12.6 Totals Data Segment, PDF p.237 (12-20), match `exact`: "Use Card Labels (in parentheses) instead of field numbers to identify total buckets."

<a id="req-tot-013"></a>
## REQ-TOT-013 - Grand Total does not equal the category totals it includes

- **Family / type / severity / scope / status:** TOT · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "carried", "derived", "undeclared"]}`
- **Check:** `grand_total_consistency` - Grand Total must equal the sum of Card Type Total Amounts of the category totals whose labels are not AO, SV1, SV3, SV4 or HD. Not judged when a label or amount is malformed; findings on stand-in values are suppressed.
- **Rule:** The Grand Total equals the sum of the category total amounts, excluding the non-financial categories authorization only, stored value activation, replacement and recharge, and host discounts.
- **Why:** ATL105 2026-5 states that the grand total includes all transactions except the non-financial categories it lists, and that each transaction changes its category and the grand total together.
- **Effect:** Inconsistent device totals cannot be balanced against the host totals, so the totals comparison the test relies on is meaningless.
- **Fix:** Recompute the Grand Total from the category totals it includes, or correct the category amounts.
- **Quotes:**
  - ✅ 9.2 Local Totals, PDF p.72 (9-8), match `exact`: "Note: The grand total includes all transactions except the non-financial transactions grouped in the following categories: AO-Authorization only Note: Cancellations of non-gift cards must subtract from the AO bucket. SV1-Stored value-Activate/deactivate SV3-Stored value-Replace card SV4-Stored value-Recharge HD-Host Discounts used for informational purposes only"
  - ✅ 9.2 Local Totals, PDF p.72 (9-8), match `exact`: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total."
  - ✅ 12.6 Totals Data Segment, PDF p.237 (12-20), match `exact`: "17 15 Card Type Total Amount 8 R Identifies the total amount for a particular card type."
- **Open question:** Section 9.2 describes device local totals ('In this example'); the rule applies its grand-total composition to the totals sent in Segment 105. Please confirm.

<a id="req-tot-014"></a>
## REQ-TOT-014 - Totals Terminal Identifier or Sequence Number missing or malformed

- **Family / type / severity / scope / status:** TOT · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["105"], "value_kinds": ["literal", "stand_in", "runtime_link", "carried", "derived", "omitted", "undeclared"]}`
- **Check:** `totals_terminal_and_sequence` - Terminal Identifier must be 1-22 alphanumeric characters; Sequence Number must be six digits 000001-999999.
- **Rule:** The Totals Data Segment carries a Terminal Identifier of up to 22 alphanumeric characters and a six-digit Sequence Number from 000001.
- **Why:** ATL105 2026-5 requires the Terminal Identifier on all messages, limits it to 22 alphanumeric characters, and defines Sequence Number as six digits from 000001 to 999999.
- **Effect:** The host cannot identify the device or the request, so the totals request is rejected.
- **Fix:** Populate the Terminal Identifier assigned to the device and a six-digit Sequence Number.
- **Quotes:**
  - ✅ 13.2 Element 102 Terminal Identifier, PDF p.417 (13-77), match `exact`: "Variable length up to 22 alphanumeric characters"
  - ✅ 13.2 Element 102 Terminal Identifier, PDF p.417 (13-77), match `exact`: "Required for all transactions and messages."
  - ✅ 13.2 Element 86 Sequence Number, PDF p.409 (13-69), match `exact`: "Valid Codes/Values: 000001-999999"

<a id="req-vi-001"></a>
## REQ-VI-001 - Segment 111 Segment Length does not match the segment's actual content

- **Family / type / severity / scope / status:** VI · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["derived", "literal", "carried", "undeclared"]}`
- **Check:** `segment_length_formula` - expected = 3 + 1 + 3 + 1 + sum_i(len(indicator_i) + len(length_i) + len(data_i)) + 1, as 3 zero-padded digits. Actual string lengths are used; a placeholder token (<NAME:...>) in an indicator or length counts at the element's fixed width 3; if any data value is a placeholder the check is skipped.
- **Rule:** Segment Length of Segment 111 must equal 3 (Segment Type) + 1 (Field Separator) + 3 (Segment Length) + 1 (Field Separator) + the indicator, length and data characters of every repetition + 1 (Field Separator after the last repetition), written as three zero-padded digits.
- **Why:** 2026-5 computes Segment Length from the lengths of all data elements plus their Field Separators, places separators only after Segment Type, after Segment Length and after the final repetition, and allows four digits only for the listed segments, which excludes Segment 111.
- **Effect:** The host finds the end of the segment through Segment Length; a wrong value shifts or truncates the variable information, so the request is rejected or its tables are misread.
- **Fix:** Recompute Segment Length from the current repetitions with the formula and write it as three zero-padded digits; recompute it whenever a table, length or data value in Segment 111 changes.
- **Quotes:**
  - ✅ 12.10 Variable Information Data Segment, PDF p.246 (12-29), match `exact`: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section."
  - ✅ 13.2 Element 84 Segment Length, PDF p.406 (13-66), match `exact`: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements."
  - ✅ 13.2 Element 84 Segment Length, PDF p.406 (13-66), match `exact`: "Segment Length can only have a length of 4 digits when transmitting the following Data Segments.  It cannot have a length of 4 digits when sending any other segment."
- **Open question:** Formula match rates on the 916 pilot Segment-111 files: A (12.10: 3+FS+3+FS+sum(3+3+len(data))+FS, actual lengths, placeholder lengths at width 3) = 896/916 (97.8%, all 20 misses are the files whose Table 004 length is an <AWAITING:...> placeholder); same with the fixed width 3 also for an empty indicator = 895/916; using the declared length values instead of the data length = 915/916 (only because the placeholder counts as 0); B (no final FS) = 0/916; C (FS between all elements) = 0/916; D (header fields not counted) = 0/916. The 2026-5 Appendix B example (054 for 45 bytes of repetitions) also matches A. Please approve formula A.

<a id="req-vi-002"></a>
## REQ-VI-002 - Variable Information Length is not the 3-digit length of its Variable Information

- **Family / type / severity / scope / status:** VI · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `variable_information_length` - For each repetition with non-empty, non-placeholder data: expected = zfill(len(data), 3); finding when the length string differs (patterns placeholder-instead-of-length, not-3-digits, length-mismatch).
- **Rule:** Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).
- **Why:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.
- **Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.
- **Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.
- **Quotes:**
  - ✅ 13.2 Element 112 Variable Information Length, PDF p.425 (13-85), match `exact`: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment."
  - ✅ 13.2 Element 112 Variable Information Length, PDF p.425 (13-85), match `exact`: "Fixed length of 3 bytes"
  - ✅ 12.10 Variable Information Data Segment, PDF p.246 (12-29), match `exact`: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section."
- **Open question:** The 20 pilot findings are Positive TCs (not negative targets) whose Table 004 length is the 39-character placeholder <AWAITING:VariableInformationLength[n]> (TC method awaiting_client_value) although the 2026-5 length for a MasterCard CVC2 is fixed at 3; please confirm these are reported as test-data defects rather than execution-readiness items.

<a id="req-vi-003"></a>
## REQ-VI-003 - Variable Information Indicator is empty or not a valid Appendix I table id

- **Family / type / severity / scope / status:** VI · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `variable_information_indicator` - Finding when the section has no repetition, or an indicator is empty/absent, not 3 characters, or not in valid_table_ids (Element 111 list 001-022, 024-028, 030-032, 034-060, 062-073, 075-082 plus Appendix I tables 029 and 033).
- **Rule:** Every Variable Information repetition must start with a populated 3-character Variable Information Indicator that is one of the table ids defined for Element 111 and Appendix I, and Segment 111 must contain at least one repetition.
- **Why:** 2026-5 marks the Variable Information Indicator as required, fixes it at three alphanumeric characters, and lists the table ids whose layouts Appendix I defines; the indicator tells the host how to read the data that follows.
- **Effect:** With an empty or unknown table id the host cannot identify or parse the variable information, so the request is rejected or the intended data is ignored.
- **Fix:** Put the correct 3-digit Appendix I table id in each repetition (for example 005 for POS entry mode) or remove the repetition, then keep both lengths consistent.
- **Quotes:**
  - ✅ 12.10 Variable Information Data Segment, PDF p.246 (12-29), match `loose`: "3 | 111 | Variable Information Indicator 3 | R | Identifies the type of variable information."
  - ✅ 13.2 Element 111 Variable Information Indicator, PDF p.422 (13-82), match `exact`: "Fixed length of 3 alphanumeric characters"
  - ✅ Appendix I Variable Information Data Layouts, PDF p.550 (I-1), match `exact`: "This appendix contains data layout information for the following variable information used in conjunction with Element No. 111 (Variable Information Indicator)."

<a id="req-vi-004"></a>
## REQ-VI-004 - Variable Information of a table repetition is empty

- **Family / type / severity / scope / status:** VI · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `variable_information_populated` - Finding for every repetition whose VariableInformation is absent or an empty string.
- **Rule:** Each Variable Information Section repetition must carry Variable Information data (at least one character) after its indicator and length.
- **Why:** 2026-5 marks Variable Information (Element 113) as required in every repetition and allows Variable Information Length values 001 to 999 only, so a repetition without data is not a valid table.
- **Effect:** An empty table gives the host no value for the indicated table and an invalid length, so the request is rejected or the table is ignored.
- **Fix:** Populate the Variable Information with the value the table's Appendix I layout requires, or remove the repetition if the table is not needed; then recompute both lengths.
- **Quotes:**
  - ✅ 12.10 Variable Information Data Segment, PDF p.246 (12-29), match `loose`: "Var. | R | Identifies the variable information."
  - ✅ 13.2 Element 112 Variable Information Length, PDF p.425 (13-85), match `loose`: "Valid Codes/Values: | 001–999"

<a id="req-vi-005"></a>
## REQ-VI-005 - Segment 111 or one of its tables exceeds the 2026-5 maximum length

- **Family / type / severity / scope / status:** VI · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `segment_111_size` - section = sum(len(indicator)+len(length)+len(data)) + 1 must be <= 991; each data <= 982.
- **Rule:** The repeated Variable Information Section, including the Field Separator after the last repetition, must not exceed 991 bytes (segment total 999), and no single Variable Information may exceed 982 characters.
- **Why:** 2026-5 limits the Variable Information Data Segment to 999 characters, the repeated section to 991 bytes and Element 113 to 982 characters.
- **Effect:** An oversized segment cannot be described by a 3-digit Segment Length and is rejected by the host.
- **Fix:** Remove tables the test does not need or shorten over-long table data to its Appendix I maximum, then recompute Variable Information Length and Segment Length.
- **Quotes:**
  - ✅ 12.10 Variable Information Data Segment, PDF p.246 (12-29), match `exact`: "It has a maximum length of 999 alphanumeric characters (01–999/a-z/A–Z)."
  - ✅ 12.10 Variable Information Data Segment, PDF p.246 (12-29), match `exact`: "This section is repeated—by Variable Information Indicator—for a total variable length of up to 991 bytes."
  - ✅ 13.2 Element 113 Variable Information, PDF p.426 (13-86), match `exact`: "Variable length of up to 982 alphanumeric characters"

<a id="req-vi-006"></a>
## REQ-VI-006 - Same Variable Information table id appears more than once in Segment 111

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **quarantined**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `duplicate_table_ids` - Finding on the second occurrence of any table id in one segment.
- **Rule:** A table id should appear at most once in one Variable Information Data Segment.
- **Why:** 2026-5 repeats the section by Variable Information Indicator but does not say whether one table id may repeat; the rule stays quarantined until this is decided.
- **Effect:** If duplicates are not allowed the host may use only one occurrence or reject the request.
- **Fix:** Merge the data into a single repetition of the table or remove the duplicate repetition.
- **Quotes:**
  - ✅ 12.10 Variable Information Data Segment, PDF p.246 (12-29), match `exact`: "This section is repeated—by Variable Information Indicator—for a total variable length of up to 991 bytes."
- **Open question:** 2026-5 does not state whether one table id may repeat within a Segment 111 (pilot: 0 duplicates in 916 segments); please decide before this rule runs.

<a id="req-vi-007"></a>
## REQ-VI-007 - POS Entry Mode (Table 005) or Terminal Capability (Table 031) missing from a financial request

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["*"]}`
- **Check:** `mandatory_tables` - Financial requests only: finding when Segment 111 is absent or lacks any of required_tables.
- **Rule:** Every Financial Transaction Request and EMV Financial Transaction Request must send Segment 111 with Table 005 (Point-of-Service Entry Mode) and Table 031 (Point-of-Service Terminal Capability Code).
- **Why:** 2026-5 states that the POS Entry Mode field and the Terminal Capability values must be populated for all transactions, including EMV, magnetic stripe and key-entered transactions from all POS devices.
- **Effect:** Without these tables the host and network cannot tell how the card was read or what the terminal can do, so the request may be declined or processed under the wrong entry rules.
- **Fix:** Add Table 005 with the 3-digit Appendix J entry mode and Table 031 with the terminal's 2-digit capability code to Segment 111, then recompute the lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - POS Entry Mode (Table 005), PDF p.555 (I-6), match `exact`: "The POS Entry Mode field must be populated for all transactions, which include EMV, Magstripe, and Key Entered transactions from all POS devices for any given solution."
  - ✅ Appendix I Variable Information Data Layouts - Terminal Capability (Table 031), PDF p.569 (I-20), match `exact`: "Terminal Capability values must be populated for all transactions, which include EMV, Magstripe, and Key Entered transactions from all POS devices for any given solution."

<a id="req-vi-008"></a>
## REQ-VI-008 - POS Condition Code (Table 030) missing on an EMV or credential-on-file request

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["Financial Transaction Request", "EMV Financial Transaction Request"], "step_roles": ["*"], "segments_present": ["111"]}`
- **Check:** `conditional_table_required` - Segment 111 present, Table 030 absent, and (EMV request or 032/08 = C or 005 positions 1-2 = 10) -> finding.
- **Rule:** Table 030 must be present in Segment 111 of every EMV request (EMV Financial Transaction Request or a request with Segment 130) and of every subsequent credential-on-file request (Table 032 sub-table 08 = C or PAN Entry Mode 10).
- **Why:** 2026-5 makes Table 030 (POS Condition Code) required for all EMV transactions, all internet-based transactions and all Credential on File transactions.
- **Effect:** Without the condition code the host cannot tell terminal class, presentation and security condition, so EMV or stored-credential rules may not be applied and the request can be declined.
- **Fix:** Add Table 030 with the 10-digit POS condition code built from Appendix Q, then recompute the lengths in Segment 111.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (I-19), match `exact`: "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions. Optional for all other transactions."
  - ✅ Appendix I Variable Information Data Layouts - Table 032 sub-table 08, PDF p.575 (I-26), match `exact`: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)."
- **Open question:** Follow-on steps of EMV transactions (reversal, void, completion, cancellation, time-out reversal) are sent without Segment 130 but keep chip entry modes 05x/07x; about 80 pilot steps lack Table 030. Are they 'EMV transactions' for Table 030? Not flagged until decided.

<a id="req-vi-009"></a>
## REQ-VI-009 - Subsequent credential-on-file request lacks the Transaction Initiation Indicator (Table 049 sub-table 02)

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"]}`
- **Check:** `subsequent_cof_initiator_required` - If 032/08 = C or 005 positions 1-2 = 10: finding when Table 049 is absent or has no sub-table 02.
- **Rule:** When a request is a subsequent credential-on-file transaction (Table 032 sub-table 08 = C, or PAN Entry Mode 10 in Table 005), Table 049 must contain sub-table 02 with M (merchant-initiated) or C (cardholder-initiated).
- **Why:** 2026-5 states that the Transaction Initiation Indicator (Table 049 sub-table 02) is required for all subsequent Credential on File transactions; value C in Table 032 sub-table 08 identifies a subsequent credential-on-file transaction.
- **Effect:** Without the initiator the network cannot classify the stored-credential transaction as merchant- or cardholder-initiated, so it may be declined or handled under the wrong rules.
- **Fix:** Add sub-table 02 (021M or 021C) to the Table 049 data, keeping other sub-tables, choose the value from the test's intent, and recompute both lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Table 049 sub-table 02, PDF p.589 (I-40), match `exact`: "This field indicates the entity initiating the transaction."
  - ✅ Appendix I Variable Information Data Layouts - Table 049 sub-table 02, PDF p.589 (I-40), match `exact`: "Note: This field is required for all subsequent Credential on File transactions."
  - ✅ Appendix I Variable Information Data Layouts - Table 032 sub-table 08, PDF p.575 (I-26), match `exact`: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)."

<a id="req-vi-010"></a>
## REQ-VI-010 - Subsequent credential-on-file request does not use POS Entry Mode 10 in Table 005

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "undeclared", "omitted"]}`; negative classes exempt: `['business_rule']`
- **Check:** `cof_entry_mode_10` - If 032/08 = C and Table 005 present: finding when 005 positions 1-2 are not 10.
- **Rule:** When Table 032 sub-table 08 is C (subsequent credential on file), the PAN Entry Mode in positions 1-2 of Table 005 must be 10.
- **Why:** 2026-5 states that POS Entry Mode 10 should be used for all subsequent credential-on-file transactions when the COF indicator is C, and Appendix Z says value 10 must be submitted in Table 005.
- **Effect:** Mixed signals (stored-credential flag with a card-read entry mode) can make the network decline the transaction or apply card-present rules.
- **Fix:** Set Table 005 to 10 followed by the PIN entry capability digit, or change Table 032 sub-table 08 if the transaction is not a subsequent credential-on-file payment.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Table 032 sub-table 08, PDF p.575 (I-26), match `exact`: "POS Entry Mode 10 should be used for all subsequent COF transactions (when the COF indicator is ‘C’)."
  - ✅ Appendix Z Stored Credential, PDF p.716 (Z-4), match `exact`: "POS Entry Mode value of ‘10’ must be submitted in Data Element 111, Table ID 05 - Point-of-Service Entry Mode"

<a id="req-vi-011"></a>
## REQ-VI-011 - MasterCard credential-on-file request lacks or mis-sets the MIT/CIT category (Table 056 sub-table 09)

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["MASTERCARD"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "undeclared", "omitted"]}`; negative classes exempt: `['business_rule']`
- **Check:** `mastercard_mit_cit_category` - MasterCard and (032/08 present or 005 = 10x): 056/09 must exist; allowed values filtered by 049/02 initiator letter and by 013 (R -> x102/x103, I -> x104, none with 032/08 = C or entry mode 10 -> x101).
- **Rule:** A MasterCard credential-on-file request (Table 032 sub-table 08 present or PAN Entry Mode 10) must carry Table 056 sub-table 09 matching the initiator in Table 049 sub-table 02 (C or M) and the payment type: recurring 102/103, installment 104, subsequent unscheduled 101.
- **Why:** 2026-5 Appendix Z states that for MasterCard the merchant needs to send MIT/CIT category and subcategory data with the value applicable to the transaction (CIT or MIT; unscheduled, standing order or subscription, installment), coded C101-C104 and M101-M104 in Table 056 sub-table 09.
- **Effect:** A missing or contradictory category misclassifies the stored-credential transaction to MasterCard, which can cause declines or wrong liability, and the test no longer exercises the intended scenario.
- **Fix:** Add or correct Table 056 sub-table 09 (0904 + value) so it matches Table 049 sub-table 02 and Table 013: C101/M101 unscheduled, C102/C103 or M102/M103 recurring, C104/M104 installment; recompute both lengths.
- **Quotes:**
  - ✅ Appendix Z Stored Credential, PDF p.713 (Z-1), match `exact`: "For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to Merchant Initiated transaction (MIT) or Cardholder initiated transaction (CIT) for initial transaction while storing credential on file."
  - ✅ Appendix Z Stored Credential, PDF p.715 (Z-3), match `exact`: "For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT Standing order (Variable amount and fixed frequency) and Subscription (fixed amount and fixed frequency) transactions."
  - ✅ Appendix Z Stored Credential, PDF p.716 (Z-4), match `exact`: "For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT unscheduled credential on file transaction."

<a id="req-vi-012"></a>
## REQ-VI-012 - Recurring or installment credential-on-file request has indicators that contradict its initiator

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "undeclared", "omitted"]}`; negative classes exempt: `['business_rule']`
- **Check:** `recurring_installment_cof_indicators` - 013 in {R,I}, 032/08 present, 049/02 in {C,M}: expect 032/08 = I for C and C for M; Table 004 present -> finding.
- **Rule:** When Table 013 is R or I and Table 049 sub-table 02 names the initiator, Table 032 sub-table 08 must be I for a cardholder-initiated (C) and C for a merchant-initiated (M) transaction, and card verification data (Table 004) must not be sent.
- **Why:** 2026-5 Appendix Z describes recurring and installment stored-credential transactions: cardholder-initiated ones carry sub-table 08 value I (Initial), merchant-initiated ones value C (Subsequent Credential on File), and CVV2 data must not be sent.
- **Effect:** Contradictory indicators misdescribe the stored-credential series to the network, so the transaction can be declined or classified as the wrong type.
- **Fix:** For a cardholder-initiated first payment use 08001I and the original entry mode; for a merchant-initiated subsequent payment use 08001C, Table 049 sub-table 02 = M and entry mode 10; remove Table 004.
- **Quotes:**
  - ✅ Appendix Z Stored Credential, PDF p.715 (Z-3), match `exact`: "When initiating a recurring transaction using a stored credential CIT (Cardholder-Initiated Transaction)"
  - ✅ Appendix Z Stored Credential, PDF p.715 (Z-3), match `exact`: "Data Element 111, Table ID 32 – POS Additional Data Information, Sub table ID 08 should have Value ‘I’ (Initial)"
  - ✅ Appendix Z Stored Credential, PDF p.713 (Z-1), match `exact`: "For all card types, Data Element 111, Table ID 32 – POS Additional Data Information, Sub table ID 08 should have value ‘C’ for Subsequent Credential on File"

<a id="req-vi-020"></a>
## REQ-VI-020 - AVS data (Table 003) is not ZIP or ZIP+4 followed by street address

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 003: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 003 data must be 9 to 29 characters: the first 9 are a 5-digit ZIP Code followed by 4 spaces or a 9-digit ZIP+4, and the remaining 0-20 characters hold street address information.
- **Why:** Appendix I defines AVS information as at most 29 characters whose first 9 are always a ZIP Code plus 4 spaces or a ZIP+4, followed by 00-20 characters of street address.
- **Effect:** The host cannot locate the postal code and address, so address verification is not performed as the test expects.
- **Fix:** Build the value as ZIP plus 4 spaces or ZIP+4, followed by up to 20 address characters, and set both lengths accordingly.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - AVS (Table 003), PDF p.554 (I-5), match `loose`: "Table Data | an | Max. Len.: 29"
  - ✅ Appendix I Variable Information Data Layouts - AVS (Table 003), PDF p.554 (I-5), match `exact`: "ZIP Code™ (5 characters), followed by 4 spaces, for a total of 9 characters; or"
  - ✅ Appendix I Variable Information Data Layouts - AVS (Table 003), PDF p.554 (I-5), match `exact`: "The remaining 00–20 characters contain street address information."

<a id="req-vi-021"></a>
## REQ-VI-021 - Card verification data (Table 004) has the wrong length for the card brand

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 004: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 004 data must be numeric with the brand's length: 3 digits for MasterCard, Visa and Discover, 4 for American Express (1-4 when the brand is unknown).
- **Why:** Appendix I defines card verification information as numeric data of at most 4 bytes: American Express 4, Discover 3, Visa 3 and MasterCard 3 bytes.
- **Effect:** A verification value of the wrong size cannot be matched by the issuer, so the CVV2/CVC2 result is not the one the test expects.
- **Fix:** Send the card's verification value with the brand's exact length and set Variable Information Length to it.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Card Verification (Table 004), PDF p.554 (I-5), match `loose`: "Table Data | n | Max. Len.: 4"
  - ✅ Appendix I Variable Information Data Layouts - Card Verification (Table 004), PDF p.554 (I-5), match `exact`: "American Express: 4 bytes Discover® Network: 3 bytes Visa®: 3 bytes MasterCard: 3 bytes"

<a id="req-vi-022"></a>
## REQ-VI-022 - POS Entry Mode (Table 005) is not a valid 3-digit Appendix J code

- **Family / type / severity / scope / status:** VI · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 005: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 005 data must be exactly 3 digits: positions 1-2 an Appendix J PAN Entry Mode (00, 01, 02, 04, 05, 07, 10, 79, 80, 82, 86, 90, 91, 95) and position 3 a PIN Entry Capability code (0, 1, 2, 3, 6, 8).
- **Why:** Appendix I fixes the POS entry mode data at 3 numeric characters and refers to Appendix J, which defines a valid code as a 2-digit PAN Entry Mode plus a 1-digit capability code from its tables.
- **Effect:** An invalid entry mode cannot be interpreted, so the transaction is declined or processed under the wrong card-read rules.
- **Fix:** Set Table 005 to the Appendix J PAN Entry Mode matching how the card is read, followed by the terminal's PIN entry capability digit (for example 051).
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - POS Entry Mode (Table 005), PDF p.555 (I-6), match `loose`: "Table Data | n | Fixed Len.: 3"
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "A valid 3-digit Point-of-Service Entry Mode code has the following components:"
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.639 (J-2), match `exact`: "The following table contains valid Terminal PIN Entry Capability Mode codes:"

<a id="req-vi-023"></a>
## REQ-VI-023 - Currency Code (Table 006) is not a 3-digit numeric code

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 006: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 006 data must be exactly 3 digits (numeric currency code, default 840).
- **Why:** Appendix I defines currency code information as numeric data of fixed length 3 identifying the currency of the country where the transaction originated.
- **Effect:** A malformed currency code cannot be interpreted, so the amount may be rejected or handled in the wrong currency.
- **Fix:** Send the 3-digit numeric currency code (840 for US dollars) with Variable Information Length 003.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Currency Code (Table 006), PDF p.555 (I-6), match `exact`: "Identifies the currency of the country in which the transaction originated."
  - ✅ Appendix I Variable Information Data Layouts - Currency Code (Table 006), PDF p.555 (I-6), match `loose`: "Table Data | n | Fixed Len.: 3"

<a id="req-vi-024"></a>
## REQ-VI-024 - SIC (Table 007) is not 4 to 6 digits

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 007: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 007 data must be a numeric SIC of 4, 5 or 6 digits.
- **Why:** Appendix I defines SIC information as numeric data with a length of 4, 5 or 6, and Element 113 says the actual SIC (4 or 5 or 6 numeric bytes) is sent.
- **Effect:** A malformed SIC cannot identify the merchant's industry, so industry-specific processing can be wrong.
- **Fix:** Send the merchant's 4- to 6-digit SIC and set Variable Information Length to its length.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - SIC (Table 007), PDF p.555 (I-6), match `loose`: "Table Length | n | Variable: 4 or 5 or 6"
  - ✅ 13.2 Element 113 Variable Information, PDF p.426 (13-86), match `exact`: "the actual SIC (4 or 5 or 6 numeric bytes) is included here."

<a id="req-vi-025"></a>
## REQ-VI-025 - Partial Approval Indicator (Table 009) is not 0, 1 or 5

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 009: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 009 data must be one character: 0 (not supported), 1 (supported) or 5 (card balance only).
- **Why:** Appendix I defines the Partial Approval Indicator data with the valid values 0, 1 and 5, and Element 113 calls it a fixed length of 1 character.
- **Effect:** An invalid indicator leaves the host unable to tell whether partial approvals are accepted.
- **Fix:** Send 0, 1 or 5 according to the merchant's partial-approval support, with Variable Information Length 001.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Partial Approval Indicator (Table 009), PDF p.557 (I-8), match `exact`: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals."
  - ✅ Appendix I Variable Information Data Layouts - Partial Approval Indicator (Table 009), PDF p.557 (I-8), match `loose`: "Valid values: 0 = | Not supported 1 = | Supported 5 = | Supports receipt of card balance, but not partial approval"
  - ✅ 13.2 Element 113 Variable Information, PDF p.426 (13-86), match `exact`: "the Partial Approval Indicator (fixed length of 1 alphanumeric characters) is included here."
- **Open question:** 8 pilot files send Table 009 = 0 (not supported) while Segment 100 Partial Approval Indicator (Element 121) = 1 (supported); 2026-5 states no consistency rule, so this is not flagged - please decide.

<a id="req-vi-026"></a>
## REQ-VI-026 - Special Payments Indicator (Table 013) is not R or I

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 013: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 013 data must be one letter: R (recurring payment) or I (installment payment).
- **Why:** Appendix I defines the Special Payments Indicator valid codes as R (Recurring payment) and I (Installment payment).
- **Effect:** Any other value cannot be mapped to a recurring or installment payment.
- **Fix:** Send R or I with Variable Information Length 001, or remove Table 013.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Special Payments (Table 013), PDF p.559 (I-10), match `exact`: "Indicates whether special payment data is present. Valid Code: R (Recurring payment) I (Installment payment)"

<a id="req-vi-027"></a>
## REQ-VI-027 - Suspected Fraud Reversal indicator (Table 017) is not the fixed value 34

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 017: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 017 data must be exactly the two digits 34.
- **Why:** Appendix I defines the Suspected Fraud Reversal Indicator data as n2 with the fixed value 34.
- **Effect:** Any other value does not signal suspected fraud, so the reversal is not flagged as the test intends.
- **Fix:** Send 34 with Variable Information Length 002.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Suspected Fraud Reversal (Table 017), PDF p.561 (I-12), match `loose`: "Table Data | n2 | Fixed value: 34"
  - ✅ Appendix I Variable Information Data Layouts - Suspected Fraud Reversal (Table 017), PDF p.561 (I-12), match `exact`: "Indicates suspected fraud in an eCommerce or card not present transaction."

<a id="req-vi-028"></a>
## REQ-VI-028 - Card Acceptor Terminal Identifier (Table 018) is not 1 to 4 digits

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 018: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 018 data must be numeric with at most 4 digits.
- **Why:** Appendix I defines Card Acceptor Terminal Identifier Information as n4 data with a table length of at most 004 that identifies the POS entry point.
- **Effect:** A malformed terminal number cannot identify the POS entry point, so routing and reporting can fail.
- **Fix:** Send the POS entry-point number as up to 4 digits and set Variable Information Length accordingly.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Card Acceptor Terminal Identifier (Table 018), PDF p.562 (I-13), match `exact`: "Variable, maximum value of 004."
  - ✅ Appendix I Variable Information Data Layouts - Card Acceptor Terminal Identifier (Table 018), PDF p.562 (I-13), match `exact`: "Indicates the Point-of-Sale (POS) entry point."

<a id="req-vi-029"></a>
## REQ-VI-029 - Customer Name (Table 027) is empty or longer than 50 characters

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 027: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 027 data must be 1 to 50 printable characters.
- **Why:** Appendix I defines Customer Name as data with a variable length of up to 50 bytes that indicates the customer name.
- **Effect:** An over-long or unprintable name is truncated or rejected by the host.
- **Fix:** Send the customer name in at most 50 printable characters and set Variable Information Length to its length.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Customer Name (Table 027), PDF p.566 (I-17), match `exact`: "Variable length of up to 50 bytes"
  - ✅ Appendix I Variable Information Data Layouts - Customer Name (Table 027), PDF p.566 (I-17), match `exact`: "Indicates the customer name"

<a id="req-vi-030"></a>
## REQ-VI-030 - Universal Unique Identifier (Table 029) is empty or longer than 41 characters

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 029: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 029 data must be 1 to 41 printable characters.
- **Why:** Appendix I defines the Universal Unique Identifier table data as ans with a variable length of up to 41 bytes.
- **Effect:** A malformed identifier cannot be matched to the original transaction.
- **Fix:** Send the UUID received for the original transaction (at most 41 characters) with the matching Variable Information Length.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Universal Unique Identifier (Table 029), PDF p.567 (I-18), match `exact`: "Variable length of up to 41 bytes"

<a id="req-vi-031"></a>
## REQ-VI-031 - POS Condition Code (Table 030) is not 10 digits with a valid terminal type

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 030: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 030 data must be exactly 10 digits, and positions 9-10 must be an Appendix Q terminal type (00-11, 19, 20, 21, 24-29).
- **Why:** Appendix I defines the POS Condition Code as a fixed length of 10 digits describing terminal class, presentation, security condition and terminal type, and refers to Appendix Q for valid entries.
- **Effect:** An invalid condition code misdescribes the terminal and presentation, so the transaction can be declined or handled under the wrong rules.
- **Fix:** Compose the 10 digits from Appendix Q (for example 0100000004 for an attended card-present ECR) and keep Variable Information Length 010.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (I-19), match `exact`: "Identifies device class, presentation data, security condition, and terminal type."
  - ✅ Appendix I Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (I-19), match `exact`: "Fixed length of 10 digits."
  - ✅ Appendix Q Valid National Point-of-Service Condition Codes, PDF p.692 (Q-3), match `loose`: "The following table contains information about valid entries for Terminal Type (Position Nos. 9– 10):"

<a id="req-vi-032"></a>
## REQ-VI-032 - Terminal Capability Code (Table 031) is not a valid 2-digit code

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 031: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 031 data must be exactly 2 digits from 00, 01, 02, 03, 04, 05, 06, 07, 09, 12.
- **Why:** Appendix I defines the Point-of-Service Terminal Capability Code as a fixed length of 2 digits and lists its valid codes.
- **Effect:** An invalid capability code misstates what the terminal can read, so the network may reject the transaction.
- **Fix:** Send the terminal's certified capability code from the Appendix I list with Variable Information Length 002.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Terminal Capability (Table 031), PDF p.569 (I-20), match `exact`: "Identifies the terminal capability code of the point-of-sale terminal. Fixed length of 2 digits."
  - ✅ Appendix I Variable Information Data Layouts - Terminal Capability (Table 031), PDF p.569 (I-20), match `exact`: "Valid codes/values:"

<a id="req-vi-033"></a>
## REQ-VI-033 - POS Additional Data (Table 032) sub-tables are malformed or use undefined values

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 032: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 032 data (at most 100 characters) must be a sequence of sub-tables, each a 2-character id, a 3-digit length and that many characters, using only sub-tables defined in Appendix I with their fixed lengths and listed values (for example 08 = I or C).
- **Why:** Appendix I defines POS Additional Data as up to 100 characters made of the listed sub-table ids, each with a fixed length and valid values; sub-table 11 is reserved.
- **Effect:** A malformed sub-table shifts the parsing of everything after it, so indicators such as the credential-on-file flag are lost or misread.
- **Fix:** Rebuild the data as id + 3-digit length + value for each needed sub-table (for example 08001C), remove undefined ones, and recompute both lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - POS Additional Data (Table 032), PDF p.570 (I-21), match `exact`: "POS Additional Data contains following sub-table ID’s."
  - ✅ Appendix I Variable Information Data Layouts - POS Additional Data (Table 032), PDF p.570 (I-21), match `exact`: "Variable length up to 100 digits."

<a id="req-vi-034"></a>
## REQ-VI-034 - Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 039: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.
- **Why:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.
- **Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.
- **Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039), PDF p.582 (I-33), match `exact`: "Fixed length of 8 bytes."
  - ✅ Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039), PDF p.583 (I-34), match `exact`: "Last registered user profile change date. It must be in DDMMCCYY format."

<a id="req-vi-035"></a>
## REQ-VI-035 - Final Amount Indicator (Table 040) is not the value 1

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 040: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 040 data must be the single character 1.
- **Why:** Appendix I lists 1 (final transaction amount may change on EMV transactions only) as the Final Amount Indicator value.
- **Effect:** Any other value is not a defined final-amount signal and the host may reject the table.
- **Fix:** Send 1 with Variable Information Length 001, or remove the table.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Final Amount Indicator (Table 040), PDF p.583 (I-34), match `loose`: "1 | Final transaction amount may change on EMV transactions only"

<a id="req-vi-036"></a>
## REQ-VI-036 - Country Subdivision (Table 041) is empty or longer than 3 characters

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 041: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 041 data must be 1 to 3 characters (ISO 3166-2 subdivision).
- **Why:** Appendix I defines Country Subdivision as an3 data with a maximum length of 3 holding the terminal's ISO 3166-2 subdivision.
- **Effect:** An over-long subdivision is rejected or truncated, so the terminal location is not reported as expected.
- **Fix:** Send the ISO 3166-2 subdivision code in at most 3 characters with the matching Variable Information Length.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Country Subdivision (Table 041), PDF p.583 (I-34), match `exact`: "Max. Len.: 3"
  - ✅ Appendix I Variable Information Data Layouts - Country Subdivision (Table 041), PDF p.583 (I-34), match `exact`: "Country subdivision value of the terminal based on ISO3166-2 standard."

<a id="req-vi-037"></a>
## REQ-VI-037 - Cardholder Language (Table 042) is not a 3-character ISO 639-2 code

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 042: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 042 data must be exactly 3 characters (ISO 639-2 language code such as eng).
- **Why:** Appendix I fixes the Cardholder Language table length at 003 and defines the data as an ISO 639-2 code (for example eng, fre).
- **Effect:** A wrong-length code cannot be mapped to a language.
- **Fix:** Send the 3-letter ISO 639-2 code with Variable Information Length 003.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Cardholder Language (Table 042), PDF p.584 (I-35), match `exact`: "Fixed Value: 003"
  - ✅ Appendix I Variable Information Data Layouts - Cardholder Language (Table 042), PDF p.584 (I-35), match `exact`: "Cardholder Language from the ISO 639-2 standard (e.g. – eng = English, fre = French)."

<a id="req-vi-038"></a>
## REQ-VI-038 - Merchant Supplementary Data (Table 049) sub-tables are malformed or hold undefined values

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 049: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 049 data (at most 500 characters) must be sub-tables of a 2-digit id (01-99), a 1-digit length (1-9) and that many characters; defined sub-tables must use their Appendix I length and values (for example 02 = M or C, 07 = Y).
- **Why:** Appendix I prescribes this format for all Table 049 sub-tables and defines each sub-table's fixed length and valid values.
- **Effect:** A malformed sub-table shifts the parsing of the remaining data, so indicators such as the transaction initiator are lost or misread.
- **Fix:** Rebuild the data as id + 1-digit length + value for each needed sub-table (for example 021C) and recompute both lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Merchant Supplementary Data (Table 049), PDF p.587 (I-38), match `exact`: "Please use the below format for all Sub-Table IDs: Sub-Table ID - n2 - Valid values [01-99] Sub-Table Length - n1 - Valid values [1-9] Sub-Table Data - an[1-9] [Maximum length - 9 bytes]"
  - ✅ Appendix I Variable Information Data Layouts - Merchant Supplementary Data (Table 049), PDF p.587 (I-38), match `exact`: "Merchant supplementary data contains the following sub-table IDs."

<a id="req-vi-039"></a>
## REQ-VI-039 - Stored Credentials Additional Data (Table 056) sub-tables are malformed or hold undefined values

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 056: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 056 data (at most 200 characters) must be sub-tables of a 2-digit id (01-24), a 2-digit length (01-35) and that many characters; defined sub-tables must use their length and values (for example 09 = C101-C104 or M101-M104).
- **Why:** Appendix I prescribes this format for all Table 056 sub-tables and defines each sub-table's length and values, including the MIT/CIT category codes of sub-table 09.
- **Effect:** A malformed sub-table shifts the parsing of the remaining data, so stored-credential details are lost or misread.
- **Fix:** Rebuild the data as id + 2-digit length + value for each needed sub-table (for example 0904C101) and recompute both lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Stored Credentials Additional Data (Table 056), PDF p.603 (I-54), match `exact`: "The format for all sub-table IDs are given below: Sub-Table ID - n2 - Valid values [01-24] Sub-Table Length – n2 - Valid values [01-35] Sub-Table Data - an[1-35] [Maximum length - 35 bytes]"
  - ✅ Appendix I Variable Information Data Layouts - Table 056 sub-table 09, PDF p.609 (I-60), match `exact`: "This field will be used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transaction (MIT)."

<a id="req-vi-040"></a>
## REQ-VI-040 - Real Time Account Updater data (Table 060) sub-tables are malformed or undefined

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 060: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 060 data (at most 100 characters) must be sub-tables of a 2-digit id (01-25), a 2-digit length (01-25) and that many characters; sub-table 01 must be Y or I and sub-table 02 must be O, each with length 01.
- **Why:** Appendix I prescribes this format for all Table 060 sub-tables and defines sub-table 01 (Y or I) and sub-table 02 (O).
- **Effect:** A malformed or unknown value leaves the host unable to tell which account-updater service is requested.
- **Fix:** Send 0101Y, 0101I or 0201O as Table 060 data and recompute both lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Real Time Account Updater (Table 060), PDF p.613 (I-64), match `exact`: "The format for all sub-table IDs are given below: Sub-Table ID - n2 - Valid values [01-25] Sub-Table Length – n2 - Valid values [01-25] Sub-Table Data - an [1-25] [Maximum length - 25 bytes]"

<a id="req-vi-041"></a>
## REQ-VI-041 - Transaction Link Identifier (Table 072) is empty or longer than 22 characters

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 072: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 072 data must be 1 to 22 printable characters.
- **Why:** Appendix I defines the Transaction Link Identifier as data with a variable length of up to 22 bytes.
- **Effect:** An over-long identifier is truncated or rejected, so the subsequent transaction is not linked as expected.
- **Fix:** Send the identifier returned for the original transaction (at most 22 characters) with the matching length.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Transaction Link Identifier (Table 072), PDF p.627 (I-78), match `exact`: "Variable length of up to 22 bytes."

<a id="req-vi-042"></a>
## REQ-VI-042 - Future Transaction Amount (Table 073) is not exactly 12 digits

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"], "value_kinds": ["literal", "derived", "carried", "stand_in", "runtime_link", "undeclared", "omitted"]}`
- **Check:** `appendix_i_table_layout` - For every Segment 111 repetition whose indicator is 073: check the Variable Information against the params (length range, charset, structure such as sub-tables or dates) for every value kind; check code lists/positions/sub-table values only when the TC element of the value is not a stand-in or runtime-linked value. Empty values and placeholders are left to REQ-VI-004/REQ-VI-002.
- **Rule:** Table 073 data must be exactly 12 digits (amount with leading zeros).
- **Why:** Appendix I defines Future Transaction Amount as n12 data with a fixed length of 12 bytes.
- **Effect:** A wrong-length amount cannot be read as the anticipated completion amount.
- **Fix:** Send the anticipated amount as 12 digits with leading zeros and Variable Information Length 012.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Future Transaction Amount (Table 073), PDF p.628 (I-79), match `exact`: "Fixed length of 12 bytes"
  - ✅ Appendix I Variable Information Data Layouts - Future Transaction Amount (Table 073), PDF p.628 (I-79), match `exact`: "This field contains a value that indicates the anticipated amount of a future completion."

<a id="req-vi-050"></a>
## REQ-VI-050 - Suspected Fraud Reversal indicator (Table 017) sent outside a purchase reversal request

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"]}`; negative classes exempt: `['business_rule']`
- **Check:** `table_context` - Table 017 present and Transaction Type not in allowed or unclear lists -> finding.
- **Rule:** Table 017 may only be sent when the Prompt Code Transaction Type is a purchase reversal (8, or C for a mail/phone reversal).
- **Why:** Appendix I states that the Suspected Fraud Reversal Indicator is sent only in a purchase reversal transaction request; Appendix G names Transaction Type 8 Purchase reversal.
- **Effect:** On another transaction type the indicator is undefined, so the host may reject the request or the fraud flag is lost.
- **Fix:** Remove Table 017 from requests that are not purchase reversals, or make the step a purchase reversal if that is the intent; recompute the lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Suspected Fraud Reversal (Table 017), PDF p.561 (I-12), match `exact`: "It is sent only in a purchase reversal transaction request."
  - ✅ Appendix G Valid Transaction Type Codes, PDF p.546 (G-2), match `loose`: "8 | Purchase reversal | Purchase reversal/void"
- **Open question:** Is a time-out reversal (Z) of a purchase a 'purchase reversal transaction request'? Z is not flagged.

<a id="req-vi-051"></a>
## REQ-VI-051 - Final Amount Indicator (Table 040) sent outside an EMV initial transaction

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"]}`; negative classes exempt: `['business_rule']`
- **Check:** `table_context` - Table 040 present and (not EMV request or step is follow-on) -> finding.
- **Rule:** Table 040 may only be sent on an initial EMV request (EMV Financial Transaction Request or a request with Segment 130) that is not a reversal, void, cancellation, completion or time-out reversal.
- **Why:** Appendix I allows the Final Amount Indicator on EMV initial transactions where the final settlement amount may differ from the authorized amount and says it should not be sent where both amounts are equal.
- **Effect:** Outside its defined use the indicator may be rejected or change amount handling from what the test expects.
- **Fix:** Remove Table 040 from non-EMV and follow-on requests; keep it only on the EMV authorization whose final amount may change, then recompute the lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Final Amount Indicator (Table 040), PDF p.583 (I-34), match `exact`: "Allowed on EMV initial transactions where the final Settlement Amount may be different from the original Authorization Amount."
  - ✅ Appendix I Variable Information Data Layouts - Final Amount Indicator (Table 040), PDF p.583 (I-34), match `exact`: "Note: This data element should NOT be sent in transactions where the final Settlement Amount will be the same as the original Authorization Amount."
- **Open question:** Purchases (Transaction Type 0/4/6) settle the authorized amount; should Table 040 on an EMV purchase be flagged? Not flagged now (one pilot business_rule negative TC tests this).

<a id="req-vi-052"></a>
## REQ-VI-052 - Real Time Account Updater data (Table 060) used where 2026-5 does not allow it

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"]}`; negative classes exempt: `['business_rule']`
- **Check:** `table_context` - Finding when sub-tables 01 and 02 are both present; separate finding when Transaction Type is outside allowed+unclear or Table 005 shows a card-read PAN Entry Mode.
- **Rule:** Table 060 must carry sub-table 01 or 02 but not both, and may only be sent on card-not-present authorization, sale or refund requests (not on reversals, voids, cancellations or balance inquiries, nor with a card-read PAN Entry Mode such as 05, 07, 90 or 91).
- **Why:** Appendix I states that Table 060 sub-tables 01 and 02 are mutually exclusive and that each applies only to card-not-present transactions and only to Auth, Sale and Refund transactions.
- **Effect:** Conflicting or misplaced account-updater requests may be rejected or processed differently from the test's expectation.
- **Fix:** Send only one of 0101Y, 0101I or 0201O, and only on card-not-present authorization, sale or refund requests; recompute the lengths.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Real Time Account Updater (Table 060), PDF p.613 (I-64), match `exact`: "Note: The sub-table IDs 01 and 02 are mutually exclusive. Merchant can send any one of them in the request, based on the type of request."
  - ✅ Appendix I Variable Information Data Layouts - Real Time Account Updater (Table 060), PDF p.614 (I-65), match `exact`: "Applicable only to Card Not Present transactions."
  - ✅ Appendix I Variable Information Data Layouts - Real Time Account Updater (Table 060), PDF p.614 (I-65), match `exact`: "Applicable only to Auth, Sale, and Refund transactions"

<a id="req-vi-053"></a>
## REQ-VI-053 - Recurring indicator R (Table 013) sent for a non-credit or ineligible card brand

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "segments_present": ["111"]}`; negative classes exempt: `['business_rule']`
- **Check:** `table_context` - Table 013 = R and (Card Type != 020 or network not eligible) -> finding.
- **Rule:** Table 013 value R may only be sent when the Prompt Code Card Type is 020 (credit) and the card is a Visa, MasterCard, Discover or American Express card.
- **Why:** Appendix I states that R is valid only if the Card Type is credit (020) and the BIN is a Visa, MasterCard, Discover or Amex card.
- **Effect:** R on another card type is invalid, so the recurring payment is rejected or not recognized as recurring.
- **Fix:** Use Card Type 020 with an eligible credit card for recurring payments, or remove Table 013 R.
- **Quotes:**
  - ✅ Appendix I Variable Information Data Layouts - Special Payments (Table 013), PDF p.559 (I-10), match `exact`: "Note: R is valid only if Card Type is “credit” (020) and the BIN is either a Visa® or MasterCard® or Discover® or Amex® cards."

<a id="req-vi-054"></a>
## REQ-VI-054 - Universal Unique Identifier (Table 029) sent on a transaction that never received one

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `uuid_only_when_received` - Table 029 (UUID) is sent only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y).
- **Rule:** Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.
- **Why:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.
- **Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.
- **Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.
- **Quotes:**
  - ✅ Appendix I Universal Unique Identifier (Table 029), PDF p.567 (I-18), match `exact`: "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027."
  - ✅ Appendix I Use Unique ID (Table 028), PDF p.567 (I-18), match `exact`: "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’."

<a id="req-vi-055"></a>
## REQ-VI-055 - POS Entry Mode 10 (credential on file) sent on a debit transaction

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["DEBIT"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `entry_mode_10_on_debit` - PAN Entry Mode 10 (credential on file) is for Visa, MasterCard, Discover credit and Amex; not for debit transactions.
- **Rule:** Entry mode 10 is used only for credit credential-on-file transactions (and debit follow-ups of a credit COF original).
- **Why:** 2026-5 Appendix J restricts PAN Entry Mode 10 to Visa, MasterCard, Discover credit and Amex, plus debit completions/reversals of a credit COF original.
- **Effect:** A PIN debit network does not accept a credential-on-file entry mode, so the debit tests use an entry mode the card program cannot have.
- **Fix:** Use the PAN Entry Mode of the actual card read for debit transactions.
- **Quotes:**
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "Entry Mode 10 is applicable  to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions where merchant or cardholder is initiating a transaction based on the credentials already stored on the file."
  - ✅ Appendix J Valid Point-of-Service Entry Mode Codes, PDF p.638 (J-1), match `exact`: "The value is also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction."

<a id="req-vi-056"></a>
## REQ-VI-056 - Visa Trusted Agent Program data (Table 010) is not the fixed 30 characters

- **Family / type / severity / scope / status:** VI · Test data defect · High · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `visa_tap_length` - Table 010 (Visa TAP) data has the fixed length 030: BID (10) + TAP (12) + TPP/VAR ID (6) + 2 reserved.
- **Rule:** Table 010 always carries 30 characters: Visa BID, Visa TAP value, First Data TPP/VAR ID and 2 reserved spaces.
- **Why:** 2026-5 fixes the Table 010 length at 030 and defines positions 1-30.
- **Effect:** The host reads 30 characters for this table, so a 3-character table shifts every following table of Segment 111.
- **Fix:** Send the 30-character Table 010 layout (zero-fill unused BID/TAP parts) with Table Length 030.
- **Quotes:**
  - ✅ Appendix I Visa Trusted Agent Program (Table 010), PDF p.557 (I-8), match `exact`: "Identifies TAP code for Visa®."
  - ✅ Appendix I Visa Trusted Agent Program (Table 010), PDF p.557 (I-8), match `exact`: "Fixed value:  030"

<a id="req-vi-057"></a>
## REQ-VI-057 - Partial Approval Indicator in Table 009 contradicts Element 121

- **Family / type / severity / scope / status:** VI · Test data defect · Medium · `td` · **proposed**
- **Applies to:** `{"programs": ["*"], "networks": ["*"], "message_types": ["*"], "step_roles": ["*"], "value_kinds": ["*"]}`
- **Check:** `partial_approval_tables_agree` - Table 009 and Element 121 both state the merchant's partial approval support; in one request they must agree.
- **Rule:** When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.
- **Why:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).
- **Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.
- **Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.
- **Quotes:**
  - ✅ Appendix I Partial Approval Indicator (Table 009), PDF p.557 (I-8), match `exact`: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals."
  - ✅ 13.2 Element 121 Partial Approval Indicator, PDF p.440 (13-100), match `exact`: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals."
  - ✅ 13.2 Element 121 Partial Approval Indicator, PDF p.440 (13-100), match `exact`: "Required on all transactions."
