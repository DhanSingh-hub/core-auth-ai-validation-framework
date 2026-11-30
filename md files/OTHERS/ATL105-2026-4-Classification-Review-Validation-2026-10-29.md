# Validation of the Test-Design Classification Review against ATL105 2026-4

| | |
|---|---|
| Date | 2026-10-29 |
| What was validated | A review of the Word document's test hierarchy, pasted in chat: its 9-row table (*Word document level / example*, *Best fit*, *Assessment*) and its 5 *Main classification issues*. Section 2 quotes every row word for word. |
| Specification | BUYPASS ATL105 Message Format Specifications **2026-4**, released October 9, 2026 ([PDF][pdf-2026-4], [text copy][spec-text-new]). 2026-3 ([PDF][pdf-2026-3]) was used only to see what 2026-4 removed. |
| Related report | [ATL105-Magstripe-Coverage-Review-2026-10-29.md](ATL105-Magstripe-Coverage-Review-2026-10-29.md). It wasn't changed. Section 4 lists where this validation corrects it. |
| Type of review | Document review only. No messages were sent to a host. |
| Status | All open items are **REVIEW_REQUIRED**. Nothing here is SME-approved. |

Page numbers are PDF pages of 2026-4 unless marked "2026-3". Each page link opens the matching line of the text copy of the PDF.

## 1. Summary

The review's structure is right: business requirement (Credit or Fleet), then transaction family, entry mode and outcome, with merchant and fleet conditions kept as test data. Two rows give a wrong reason or overstate a limit, and six are right but leave out something ATL105 defines.

| Verdict | Rows | Meaning |
|---|---|---|
| Right | 1, 5, 7, 9, 13, 14 | Every claim in the row matches ATL105. |
| Right, incomplete | 2, 3, 4, 6, 8, 11 | Nothing is wrong, but ATL105 defines something the test design needs. |
| Partly wrong | 10, 12 | At least one claim conflicts with ATL105. |

## 2. Row-by-row validation

Columns 2 to 4 quote the review word for word. Rows 1 to 9 are its level table. Rows 10 to 14 are its *Main classification issues*: column 2 holds the issue heading and column 4 the rest of its text; they have no *Best fit*.

| # | Word document level / example | Best fit (review) | Assessment (review) | Verdict | What is right | What is wrong or missing, and why | ATL105 2026-4 evidence |
|---|---|---|---|---|---|---|---|
| 1 | Credit; Fleet | BR scope or configuration dimension | Keep Credit and Fleet distinct. A Mastercard Credit BR should not silently include Fleet. | **Right** | Credit cards and fleet cards are separate network types. For Mastercard they have separate card types, `020` Credit and `080` MasterCard fleet, and the card type is part of the Prompt Code. Fleet requests also carry fleet data (Segment 101). So Fleet can't sit unnoticed inside a Credit BR. | Nothing wrong. One caveat, for Visa only: the Table Load card-type list shows `020` for both Visa Fleet and Credit, so Visa fleet can't be told apart by card type alone (SME item 4). | [§5, p.51][n-L2898], [p.51][n-L2907], [p.521][n-L28504], [p.522][n-L28547], [p.545][n-L29399], [p.226][n-L13014], [p.518][n-L28377] |
| 2 | Purchase/Capture | Transaction family / flow under a BR | Correct transaction category for the Credit purchase branch. | **Right, incomplete** | Purchase/Capture is Transaction Type `0`, the credit purchase family. | Type `0` means "point-of-sale purchase/preauthorized completion", so it covers more than a plain sale. A purchase that includes an Approval Number is treated as preauthorized and isn't sent for authorization, and `0` also completes an AFP prepay started at an inside POS device. Customer-activated (`4`) and Mail/Phone (`6`) purchases are separate types. Each scenario must say which case it tests. | [p.545][n-L29407], [p.368][n-L21566], [p.545][n-L29415] |
| 3 | EMV Contact Chip, EMV Contactless, Magstripe, Manual | Entry-mode scenario dimensions | Reasonable TS grouping, subject to the selected card/device configuration. | **Right, incomplete** | These are PAN Entry Modes `05` (contact chip), `07` (contactless chip), `90` (magnetic stripe, full track) and `01` (manual). The third digit of the entry mode depends on the device: `8` for a contactless magstripe reader with no chip reader, `1` for EMV, otherwise `1` or `2` depending on whether PIN debit is enabled. So "subject to the card/device configuration" is right. | Appendix J has more entry modes the grouping must place: chip fallback to magstripe `80`, chip fallback to manual `79`, contactless magstripe `91`, mobile `82`, credential on file `10`, dual-interface `86` and chip with unreliable CVV data `95`. Follow-ups of a `90` original use `02`. The approved template already has 8 entry-mode scenarios. | [p.638][n-L34752], [p.638][n-L34764], [p.638][n-L34763], [p.638][n-L34769], [p.638][n-L34776], [p.639][n-L34802], [p.639][n-L34812] |
| 4 | “Approved”, “Declined” | Test-case outcomes | Appropriate TC variants if the request, response and expected result are specified. The host’s approval is not guaranteed by ATL105. | **Right, incomplete** | ATL105 defines how the host reports a result, not the issuer's decision. BUYPASS defines the Decline Code, and any valid code may come back, so the test must state the expected result. | "Approved" isn't one value. The Response Code (Element 83) is `0` for an approved Purchase/Capture, `2` for Authorization Only, `3` for Authorization Only with AVS, `4` for Purchase/Capture with AVS and `F` for a partial approval. `1` means declined for everything except a communications test. Each test must name the value it expects. | [p.403][n-L23170], [p.404][n-L23209], [p.379][n-L22071] |
| 5 | “Purchase → TOR”, “Purchase → Reversal” | Multi-step test cases | Appropriate when the original request, timeout/response, correlation fields, follow-up message and expected outcome are explicit. | **Right** | ATL105 defines each part. Timeout: no response within the device's 30-second interval, or a late response. Correlation: Sequence Number, Account Number and dollar amount match a request to its response; reversals and TORs reuse the original Sequence Number; reversals need the Approval Number. Follow-up message: card data is only `PAN=YYMM`. Outcome: any host response, approval or decline, completes a TOR. | Nothing wrong. Useful detail: a purchase reversal is Transaction Type `8` and a TOR is `Z`; a follow-up of a `90` original uses entry mode `02` (row 3). | [§2.3.1, p.40][n-L2166], [p.40][n-L2192], [p.409][n-L23448], [p.368][n-L21566], [p.94][n-L4573], [§2.3.4, p.47][n-L2730], [p.546][n-L29433], [p.546][n-L29467] |
| 6 | Settlement, refund, void refund, reconciliation | Separate transaction or operational flows | These should not automatically be treated as outcomes of a Purchase/Capture TC. Model their own flow and prerequisites; link them to the purchase where needed. | **Right, incomplete** | Each has its own message. A refund is a Merchandise Return (`7`), a void refund is a Void of a Merchandise Return (`U`), and settlement and reconciliation work on totals (Totals request). None of them is an outcome of a purchase. | Settlement isn't a message about one purchase. Purchase/Capture already captures the sale, and every transaction changes the device totals: a sale adds to the count and amount, a reversal subtracts from both, and a return adds to the count but subtracts from the amount. A queued TOR should be sent just before the settlement request. On linking: ATL105 makes the void refund a follow-on of the refund, but never makes a refund a follow-on of a purchase. Only the Mastercard Transaction Link Identifier can link them, and ATL105 doesn't require it on a refund (row 10). | [p.546][n-L29432], [p.546][n-L29454], [§11.4, p.178][n-L8585], [p.72][n-L3731], [p.40][n-L2186], [p.365][n-L21456], [p.627][n-L34047] |
| 7 | Chargeback / chargeback reversal | External dispute lifecycle | Not established as an ATL105 terminal-message flow by this document. Keep separate or ask the SME for its source and test boundary. | **Right** | ATL105 has no chargeback transaction type or message. "Chargeback" appears only twice in 2026-4: Mastercard's chargeback protection period for authorizations (30 days for preauthorizations, 7 days for others) and a lodging and rental note. | Nothing wrong. The Mastercard protection period belongs to authorization-hold tests, not to a chargeback flow. | [p.545][n-L29407], [p.545][n-L29392], [p.729][n-L39194] |
| 8 | Offline EMV approval/decline | Terminal/kernel behaviour | Potentially valid device testing, but not the same as an online ATL105 host-message outcome. Keep as a separate test layer unless the applicable source defines the expected behaviour. | **Right, incomplete** | ATL105 doesn't define the offline approve or decline decision, so it isn't an online host outcome. Nothing in ATL105 covers an offline decline. | ATL105 does define what follows an offline approval, and that part can be tested against it. An offline-approved Sale or Pre-Auth must send full track data, all offline transactions send full unaltered track data, and offline transactions go to the host only after every queued TOR has a valid response. The host also downloads EMV floor limits for each card type, with a Stand-in Indicator (no stand-in, domestic only, or domestic and foreign). | [p.81][n-L4054], [p.95][n-L4597], [p.40][n-L2188], [p.337][n-L19423], [p.495][n-L27258] |
| 9 | Merchant type, Driver ID, Vehicle ID, limits | Fleet conditions/test-data dimensions | These are not test cases by themselves. A TC must state the specific configured condition, input value and expected behaviour. | **Right** | Each one is a data value, not a flow. Merchant type is the SIC (Segment 111, Table `007`). Vehicle Number and Driver Number are fields of the Fleet Data Segment (101), and Vehicle ID and Driver ID are prompts in the Enhanced Fleet Request. Invalid driver and vehicle numbers have their own decline codes (Appendix H). ATL105 doesn't define fleet limits (§10.6). | Nothing wrong. | [p.555][n-L29834], [p.226][n-L13057], [p.226][n-L13064], [p.292][n-L17074], [p.548][n-L29522], [§10.6, p.123][n-L5788] |
| 10 | **Refunds are not just Purchase/Capture outcomes.** | - | A refund should be represented as its own Merchandise Return flow, with the original purchase or other required context linked where applicable. 2026-4 reserves Appendix X and Table 032/Subtable 11, so partial-refund rules cannot be inferred from that retired content. See `ATL105 2026-4 extracted text`. | **Partly wrong:** conclusion right, reason wrong | A refund is its own flow: Merchandise Return (`7`), voided with `U`. 2026-4 did remove the content of Appendix X and Table `032` sub-table `11` and mark both "Reserved". Neither version has a partial-refund rule, so the conclusion stands. | The reason is wrong, because the retired content never held partial-refund rules. In 2026-3, Appendix X was "Online Refund/Refund Authorization". A `Y` indicator in Table 32 sub-table 11 asked for online authorization of a Merchandise Return (Visa, MasterCard, Amex, Discover) and was repeated on the refund's reversals, follow-ups and TORs. Such a refund was expected to be declined only if the issuer couldn't be reached or the account wasn't valid, though the issuer could still decline it. So 2026-4 removed online refund authorization. "Partial refund", "partial return" and "partial merchandise" appear in neither version. "Linked where applicable" also has thin support: ATL105 never lists a refund as a follow-on of a purchase. Only the Mastercard Transaction Link Identifier can link them (requested in Table `049` sub-table `22`, returned in Table `038`, sent in Table `072`), and ATL105 doesn't require it on a refund (SME items 1 to 3). | [p.546][n-L29432], [p.546][n-L29454], [p.2][n-L76], [p.576][n-L30734], [p.709][n-L38168], [2026-3 p.702][L35841], [p.365][n-L21456], [p.310][n-L18017], [p.596][n-L31948], [p.669][n-L36499], [p.627][n-L34047] |
| 11 | **“Fallback to Magstripe (Track 2 to Track 1)” combines separate ideas.** | - | ATL105 describes sending unaltered Track 1 if Track 2 cannot be read, before manual entry; chip fallback is a different path. Give each its own precisely described test. | **Right, incomplete** | Track support (§10.1.1.2): Track 2 is the default, and if it can't be read the device sends unaltered Track 1 on the initial transaction, before manual entry. Chip fallback is separate: ATL105 defines "Fallback" only as accepting a chip card by magnetic stripe at a chip-capable device (§10.14.4), with entry mode `80`. | There's a third path, manual entry: after three failed swipes (§10.1.1.3), or chip fallback to manual (`79`). Calling Track 2 to Track 1 a "fallback" clashes with ATL105's definition, so name it track support. For Amex the order is reversed: Track 1 first, then unaltered Track 2. Follow-up transactions use truncated Track 2. | [§10.1.1.2, p.81][n-L4051], [p.81][n-L4062], [p.81][n-L4064], [§10.1.1.3, p.81][n-L4066], [§10.14.4, p.162][n-L7706], [p.638][n-L34764], [p.638][n-L34763], [p.94][n-L4558] |
| 12 | **Fleet needs its own source boundary.** | - | ATL105 Section 10.6 directs readers to the current Petroleum Industry Processing Specifications for Fleet processing requirements. So the Word document’s Fleet controls, limits and fuel flows cannot be certified from ATL105 alone. | **Partly wrong** | §10.6 does refer readers to the latest Petroleum Industry Processing Specifications for fleet card processing requirements, and ATL105 doesn't define fleet limits. | "Fuel flows" is wrong: they aren't fleet-only, and ATL105 defines them for all cards. Automated fuel pump preauthorization and capture cover credit, debit, fleet and oil company cards (§8.1). Fuel Purchase Amount (Element 41) is "included on any transactions with fuel sales". The Product Code Data Segment (102) "can be used for all card types except for Comdata cards". Appendix B is a credit purchase with fuel. "Fleet controls" is overstated: ATL105 defines the fleet message data (Segments 101, 145 and 146) and the Purchase Restriction Method (Table `049` sub-table `18`), which "MUST be present for ALL MasterCard Enhanced EMV Fleet transactions". It also defines the Host-based Purchase Restriction (Table `034`) for Visa Fleet EMV 2.0 and MasterCard Enhanced Fleet EMV; its values come from Conexxus PSPC. Fleet processing rules, such as limits, still need the Petroleum spec. | [§10.6, p.123][n-L5788], [§8.1, p.60][n-L3281], [p.385][n-L22342], [p.229][n-L13185], [p.505][n-L27667], [p.226][n-L13014], [p.289][n-L16870], [p.298][n-L17336], [p.595][n-L31877], [p.665][n-L36291], [p.666][n-L36323] |
| 13 | **Some headings are conditions, not test scenarios.** | - | For example, “Fuel Merchant” or “Restricted Merchant” needs concrete configuration and expected behaviour before it can become an executable TC. | **Right** | "Fuel Merchant" is merchant configuration: the SIC (Segment 111, Table `007`). ATL105 recommends `5542` for CAT (outside) and `5541` for inside transactions when the merchant uses velocity processing. "Restricted Merchant" isn't an ATL105 term; the nearest concepts are the fleet Purchase Restriction Method and Host-based Purchase Restriction. | Nothing wrong. "Restricted Merchant" needs an SME definition before it can be tested (SME item 5). | [p.555][n-L29834], [p.85][n-L4178], [p.595][n-L31848], [p.665][n-L36291] |
| 14 | **A leaf label is not yet a complete TC.** | - | “Approved” needs the request data, response/result, applicable message template and source. “Timeout reversal” needs the original transaction and matching identifiers, timeout condition, TOR steps and expected queue/response behaviour. | **Right** | ATL105 defines every item listed, so each can be stated and cited: the message template (Financial Transaction Request, §11.1.1, or EMV Financial Transaction Request, §11.8.1), the result (Response Code, Element 83), the timeout condition (the 30-second interval, §2.3.1) and the matching identifiers (Sequence Number, Account Number, amount). For the TOR queue, the TOR waits and is sent ahead of the device's next financial transaction, or just before settlement. It's never sent before the 30-second timeout, is tried at most 3 times, goes out no more than once every 30 seconds when several are queued, and should be sent on the same business day. Any response clears it. | Nothing wrong. Section 5 lists what a complete test case states. | [§11.1.1, p.166][n-L7851], [§11.8.1, p.204][n-L10309], [p.403][n-L23170], [§2.3.1, p.40][n-L2166], [p.40][n-L2192], [p.40][n-L2181], [§2.3.4, p.47][n-L2730], [p.47][n-L2743] |

## 3. Effect on the template

- **Settlement test cases sit under the purchase scenario.** TC-002246 to TC-002251 are filed under Purchase/Capture – Magnetic Stripe (BR1_TS3). Model settlement as its own Totals request flow, with the purchase as a linked prerequisite.
- **Refunds are in the right place in the template:** Merchandise Return – Magnetic Stripe (BR1_TS23). The possible-test list puts them under the Magstripe purchase list instead (rows 25-29).
- **Possible-test row 33 ("Fallback Magstripe Transaction") is two tests:** chip fallback (BR1_TS6, TC-002288 to TC-002299) and Track 1 when Track 2 can't be read (TC-002234).

## 4. Where this validation corrects the coverage report

The [coverage report](ATL105-Magstripe-Coverage-Review-2026-10-29.md) wasn't changed. Read these items with the corrections below.

| Coverage report item | What it says | Correction |
|---|---|---|
| Section 2, row 23 (Settlement) | Covered by TC-002246 to TC-002251 | Covered, but filed under the purchase scenario (section 3). |
| Section 2, row 26 (Partial Refund) | No rule ties a refund to the original sale | For Mastercard, the Transaction Link Identifier can link later transactions to the original (row 10). ATL105 doesn't say a refund must carry it. There's still no partial-refund rule. |
| Section 2, row 33 (Fallback) | One flow: chip fallback, BR1_TS6 | Two flows: chip fallback (BR1_TS6) and Track 1 when Track 2 can't be read (TC-002234). |
| Section 5, SME item 6 (Void of a Merchandise Return) | The matching rules in Elements 5 and 86, and the follow-up card-data list in §10.1.8.2, don't name `U` | Still open: the 2026-4 follow-up card-data list still doesn't include it ([p.95][n-L4587]). But ATL105 does list Void of a Merchandise Return as a follow-on transaction ([p.365][n-L21456], [p.310][n-L18017]). |
| Section 5, SME item 7 (partial and multiple refunds) | ATL105 has no link to the original sale and no cumulative limit | No cumulative limit: right. No link: wrong for Mastercard (see row 26). |
| Section 5, SME item 11 (refunds under 2026-4) | Appendix X is "Reserved" in 2026-4 | Table `032` sub-table `11` is also "Reserved" ([p.576][n-L30734]). What 2026-4 removed is online refund authorization, not partial-refund rules. |

## 5. What a complete test case states

| Part | What it must state | ATL105 2026-4 |
|---|---|---|
| Preconditions | Terminal and merchant setup (Terminal Identifier, Element 102); card (Mastercard account number, Card Type `020`); Partial Approval support (Element 121); cut type (variable-cut merchant, for `222222`) | [p.417][n-L23789], [p.521][n-L28504], [p.440][n-L24849], [p.78][n-L3939] |
| Request | Message (Financial Transaction Request, or EMV Financial Transaction Request), Prompt Code, entry mode, card data, amounts, Sequence Number | [§11.1.1, p.166][n-L7851], [§11.8.1, p.204][n-L10309] |
| Condition | For example: a time-out with no response, a response the device can't recognize, a late approved response | [§2.3.1, p.40][n-L2166], [§2.3.3, p.45][n-L2517], [§2.3.2, p.43][n-L2383] |
| Expected result | Element 83, 5, 6 and 26 values, or "no host message" for terminal-side checks | [p.404][n-L23209] |
| Follow-up correlation | Same Sequence Number, `PAN=YYMM` card data, amount rules, Approval Number | [p.409][n-L23448], [p.94][n-L4573], [p.368][n-L21566] |
| Follow-up behaviour | TOR queueing and retries, effect on totals | [p.40][n-L2181], [p.47][n-L2735], [p.72][n-L3731] |
| Source | ATL105 version, page and line of each rule being tested | - |

## 6. Open SME items from this validation (REVIEW_REQUIRED)

1. **Refund link to the purchase (Mastercard).** Must a refund carry the original purchase's Transaction Link Identifier? ATL105 offers it ([p.627][n-L34047]) but doesn't require it.
2. **Partial, multiple and over-amount refunds.** Neither ATL105 version has a rule. The business or network rule is needed before these can be tested.
3. **Online refund authorization on 2026-4.** Appendix X and Table `032` sub-table `11` are reserved. Confirm how refunds behave if the release moves to 2026-4, and whether existing refund test cases assume the old indicator.
4. **Visa Fleet card type.** The Table Load list shows `020` for both Visa Fleet and Credit ([p.518][n-L28377]). Confirm how Visa fleet cards are identified.
5. **"Restricted Merchant".** Define it. ATL105 has no such concept; the nearest is the fleet Host-based Purchase Restriction.
6. **Fleet processing behaviour.** Fleet limits and controls need the Petroleum Industry Processing Specifications, which weren't reviewed.
7. **Void of a Merchandise Return matching.** Which fields must match the refund? This is coverage report SME item 6, still open.

## 7. How this validation was done

**Sources**
- **ATL105 2026-4:** [PDF][pdf-2026-4], read through its text copy [extracted_text_new.txt][spec-text-new]. The `--- PAGE n ---` markers in the text match the PDF page numbers.
- **2026-4 change log** ([p.2][n-L76]), to find what 2026-4 changed.
- **ATL105 2026-3:** [PDF][pdf-2026-3] and [extracted_text.txt][spec-text], only to read what Appendix X held before 2026-4 removed it.
- **The review** pasted in chat (its 9-row table and 5 classification issues), quoted word for word in section 2.
- **Template workbook:** `Approved Template and possible test_cases.xlsx`, as read for the coverage report.

**Method**
1. Copied the review's 14 rows into the table word for word and split each assessment into separate claims, because one row can be partly right and partly wrong.
2. For each claim, searched the 2026-4 text for its terms, for example: Merchandise Return, Void of Merchandise Return, Follow-on, Transaction Link Identifier, partial refund, fallback, Track 1, fleet, fuel, Petroleum, restriction, SIC, offline, floor limit, stand-in, chargeback, Totals, TOR. Then read the section, data element or appendix that governs it.
3. Re-read every cited line in the 2026-4 text, including the ones from the earlier version of this file.
4. Gave each row one verdict: Right, Right but incomplete, or Partly wrong.
5. For refunds, compared 2026-3 Appendix X with the 2026-4 change log and text to see exactly what was removed.
6. Took page numbers from the page markers in the text copy, using a read-only script. This corrected two page numbers in the earlier version: Appendix X "Reserved" is on page 709 (not 708), and the Stand-in Indicator is on page 495 (not 496).

**Limits**
- Document review only; nothing was sent to a host.
- The text copy hasn't been visually checked against the PDF tables.
- The Petroleum Industry Processing Specifications weren't reviewed.

## 8. Manual verification steps

1. Open the 2026-4 PDF at page 2. Confirm the refund changes are I-27 (Table `032` sub-table `11`) and X-1 (Appendix X).
2. Open the 2026-3 PDF at page 702 (Appendix X). Confirm it only defines the online refund-authorization indicator and has no partial-refund rule.
3. Search the 2026-4 PDF for "partial refund", "partial return", "Follow-on" and "Transaction Link Identifier". Confirm row 10.
4. Search the 2026-4 PDF for "fuel", "fleet" and "Purchase Restriction". Confirm row 12.
5. For each row in section 2, open every evidence link, confirm the wording, and check that the verdict follows from it.
6. Record any disagreement as an SME item, not as a fix.

[pdf-2026-3]: ../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf
[pdf-2026-4]: ../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf
[spec-text]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt
[spec-text-new]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt
[L35841]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L35841
[n-L76]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L76
[n-L2166]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2166
[n-L2188]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2188
[n-L2192]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2192
[n-L2383]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2383
[n-L2517]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2517
[n-L2735]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2735
[n-L3281]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L3281
[n-L3731]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L3731
[n-L3939]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L3939
[n-L4051]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4051
[n-L4054]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4054
[n-L4178]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4178
[n-L4573]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4573
[n-L4587]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4587
[n-L5788]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L5788
[n-L7706]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L7706
[n-L7851]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L7851
[n-L8585]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L8585
[n-L10309]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L10309
[n-L13014]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L13014
[n-L16870]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L16870
[n-L17336]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L17336
[n-L18017]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L18017
[n-L19423]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L19423
[n-L21456]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L21456
[n-L21566]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L21566
[n-L22342]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L22342
[n-L23209]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L23209
[n-L23448]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L23448
[n-L23789]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L23789
[n-L24849]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L24849
[n-L27258]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L27258
[n-L27667]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L27667
[n-L28377]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L28377
[n-L28504]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L28504
[n-L28547]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L28547
[n-L29392]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29392
[n-L29407]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29407
[n-L29415]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29415
[n-L29432]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29432
[n-L29454]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29454
[n-L29467]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29467
[n-L29834]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29834
[n-L30734]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L30734
[n-L31948]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L31948
[n-L34047]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L34047
[n-L34763]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L34763
[n-L36291]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L36291
[n-L36499]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L36499
[n-L38168]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L38168
[n-L2181]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2181
[n-L2186]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2186
[n-L2730]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2730
[n-L2743]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2743
[n-L2898]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2898
[n-L2907]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L2907
[n-L4062]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4062
[n-L4064]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4064
[n-L4066]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4066
[n-L4558]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4558
[n-L4597]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L4597
[n-L13057]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L13057
[n-L13064]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L13064
[n-L13185]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L13185
[n-L17074]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L17074
[n-L22071]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L22071
[n-L23170]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L23170
[n-L29399]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29399
[n-L29433]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29433
[n-L29522]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L29522
[n-L31848]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L31848
[n-L31877]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L31877
[n-L34752]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L34752
[n-L34764]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L34764
[n-L34769]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L34769
[n-L34776]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L34776
[n-L34802]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L34802
[n-L34812]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L34812
[n-L36323]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L36323
[n-L39194]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L39194
