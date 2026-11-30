# ATL105 Magstripe Test Coverage Review: Approved Template vs ATL105 2026-3

| | |
|---|---|
| Date | 2026-10-29 |
| Specification | BUYPASS ATL105 Message Format Specifications 2026-3 ([PDF][pdf-2026-3]); rules re-checked in 2026-4 ([PDF][pdf-2026-4]) |
| Template | `Approved Template and possible test_cases.xlsx` (user's Downloads folder), sheets **Approved Template** and **Possible Test Cases by Entry** |
| Scope | Mastercard Credit, **Magstripe** column of *Possible Test Cases by Entry* (column F, rows 6-35, 30 items) |
| Type of review | Document review only. No messages were sent to a host. |
| Status | All open items are **REVIEW_REQUIRED**. Nothing here is SME-approved. |

Page numbers are PDF pages of the 2026-3 specification. Each page link opens the matching line of the text copy of the PDF ([extracted_text.txt][spec-text]).

## 1. Summary

- **All 30 Magstripe items:** 11 covered by the template, 4 partly covered, 15 missing.
- **Why the 15 are missing:**
  - 4 are fully defined by ATL105 and should be added: Declined, Issuer Timeout, High-Value Purchase, Low-Value Purchase.
  - 6 are only partly defined by ATL105, so their expected results need SME input: Insufficient Credit Limit, Restricted/Lost/Stolen Card, Invalid Merchant Configuration, Stand-In Approval, Settlement Failure Recovery, Partial Refund.
  - 5 are not in ATL105 at all: Stand-In Decline, Multiple Partial Refunds, Refund Exceeding Original Purchase, Chargeback Initiation, Chargeback Reversal.
- **The 18 flows in the original request:** 7 covered, 3 partly covered, 8 missing.
- **Titles only:** the template has test-case titles but no steps, test data or expected results. "Covered" means a matching title exists. It does not mean the test data was checked.

### The 18 requested flows at a glance

| Requested flow | Sheet row | Template | ATL105 |
|---|---|---|---|
| Approved | 6 | Covered | Yes |
| - Purchase Reversal | 21 | Covered | Yes |
| - Timeout Reversal | 22 | Covered | Yes |
| - Settlement | 23 | Covered | Partly |
| -- Full Refund | 25 | Covered | Yes |
| -- Partial Refund | 26 | Missing | Partly |
| -- Multiple Partial Refunds | 27 | Missing | No rule |
| -- Void Refund | 29 | Covered | Partly |
| -- Chargeback | 30 | Missing | No |
| --- Chargeback Reversal | 31 | Missing | No |
| -- Reconciliation | 32 | Partly | Partly |
| Declined | 7 | Missing | Yes |
| Issuer Timeout | 12 | Missing | Yes |
| Communication Failure | 13 | Partly | Yes |
| Fallback Processing | 33 | Covered | Yes |
| Duplicate Prevention | 16 | Partly | Partly |
| Stand-In Approval | 14 | Missing | Partly |
| Stand-In Decline | 15 | Missing | No |

The original list labels both Approved and Declined as "(b)".

## 2. Coverage matrix (all 30 Magstripe items)

"Yes" means ATL105 defines the message and its rules. "Partly" means some rules are missing. "No" means ATL105 doesn't cover it. The 18 requested flows are in **bold**.

| Row | Magstripe test | Template test cases | Template | ATL105 | Source |
|---|---|---|---|---|---|
| 6 | **Successful Magstripe Purchase Approval** | TC-002233; also TC-002234 (Track 1) and TC-002235 (RFID-equipped terminal) | Covered | Yes: Response Code (Element 83) `0` | [p.397][L21224] |
| 7 | **Magstripe Purchase Declined** | - | Missing | Yes: Element 83 `1` with a Decline Code (Element 26) | [p.397][L21224], [p.372][L20111] |
| 8 | Insufficient Credit Limit | - | Missing | Partly: an ordinary decline; ATL105 defines no reason codes | [p.372][L20111] |
| 9 | Expired Card Purchase | TC-002258 (terminal rejects it; nothing sent to host) | Covered | Yes: the terminal checks expiry for credit cards | [p.79][L3822] |
| 10 | Restricted/Lost/Stolen Card | - | Missing | Partly: an ordinary decline only | [p.372][L20111] |
| 11 | Invalid Merchant Configuration | - | Missing | Partly: an ordinary decline only | [p.372][L20111] |
| 12 | **Issuer Timeout** | - | Missing | Yes: Decline Code `4I` or `6C` ("Transaction timed out"), then resubmit | [p.542][L27405] |
| 13 | **Network Communication Failure** | TC-002241, TC-002243, TC-002244, TC-002245 | Partly: no "line marked down / communications test" case | Yes | [p.38][L1983], [p.43][L2329], [p.57][L3047] |
| 14 | **Stand-In Approval** | - | Missing | Partly: ATL105 only covers the merchant's own offline approval | [p.38][L2005], [p.59][L3145] |
| 15 | **Stand-In Decline** | - | Missing | No: network stand-in is only mentioned in AVS/CVV2 result text | [p.639][L33147], [p.642][L33264] |
| 16 | **Duplicate Purchase Prevention** | TC-002255 (reversal already done, then TOR), TC-002254 (TOR with no original) | Partly: no case for a purchase sent twice | Partly | [p.402][L21458], [p.38][L2012], [p.38][L2021] |
| 17 | High-Value Purchase | - | Missing | Yes: Mastercard maximum is `9999999` ($99,999.99); 8 digits is allowed for Amex only | [p.386][L20713] |
| 18 | Low-Value Purchase | - | Missing | Yes: minimum is `1` ($0.01) | [p.378][L20376] |
| 19 | Partial Approval | TC-002236 to TC-002239, TC-002256 | Covered | Yes | [p.82][L3902], [p.433][L22824] |
| 20 | Customer Cancels Purchase | TC-002240 (purchase reversed after approval) | Covered | Yes: Purchase Reversal, Transaction Type `8` | [p.539][L27302] |
| 21 | **Purchase Reversal** | TC-002240, TC-002237, TC-002247 | Covered | Yes | [p.361][L19617], [p.402][L21458] |
| 22 | **Timeout Reversal** | TC-002238, TC-002241 to TC-002245, TC-002249, TC-002254, TC-002255 | Covered | Yes | [p.37][L1959], [p.45][L2540], [p.539][L27336] |
| 23 | **Approved Purchase Settlement** | TC-002246 to TC-002251 | Covered | Partly: host totals only; clearing isn't in ATL105 | [p.75][L3645], [p.175][L8250] |
| 24 | Settlement Failure Recovery | - | Missing | Partly: declined totals response only | [p.180][L8570] |
| 25 | **Full Refund** | TC-002422, TC-002248 | Covered | Yes: Merchandise Return, Transaction Type `7` | [p.539][L27301], [p.702][L35841] |
| 26 | **Partial Refund** | - | Missing | Partly: no rule ties a refund to the original sale | - |
| 27 | **Multiple Partial Refunds** | - | Missing | No rule | - |
| 28 | Refund Exceeding Original Purchase | - | Missing | No rule | - |
| 29 | **Void Refund** | TC-002423 | Covered | Partly: ATL105 doesn't say which fields must match | [p.539][L27323] |
| 30 | **Chargeback Initiation** | - | Missing | No: only a note on Mastercard's chargeback protection period | [p.538][L27262] |
| 31 | **Chargeback Reversal** | - | Missing | No | - |
| 32 | **End-of-Day Reconciliation** | TC-002246 to TC-002250 (totals only) | Partly: no case comparing terminal totals with host totals | Partly: balancing is an example design only | [p.64][L3303], [p.69][L3464], [p.74][L3634] |
| 33 | **Fallback Magstripe Transaction** | BR1_TS6: TC-002288 to TC-002299 | Covered | Yes: chip card swiped on an EMV terminal uses entry mode `80` | [p.159][L7387], [p.631][L32511] |
| 34 | Manual Intervention Required After Read Error | TC-002272, TC-002287 (BR1_TS5) | Covered | Yes: manual entry after 3 failed swipes | [p.79][L3841] |
| 35 | Consecutive Successful Purchases | TC-002244 (only as part of a TOR flow) | Partly | Yes: each request gets a new Sequence Number | [p.38][L2012], [p.402][L21458] |

## 3. Rules that apply to every Magstripe test

- **Card data:** Track 2 by default, sent as Account Number (Element 2) `=` Card Discretionary Block Data (Element 12), up to 37 characters. Use Track 1 only if Track 2 can't be read (`^` separator, up to 76 characters, credit only). Sources: [p.356][L19397], [p.364][L19751], [p.79][L3826].
- **POS Entry Mode** (Segment 111, Table `005`) is required on every transaction ([p.548][L27677]):
  - `901` if PIN debit is enabled on the terminal ([p.632][L32559])
  - `902` if it isn't ([p.632][L32559])
  - `908` for a contactless magstripe reader on a terminal without a chip reader ([p.632][L32555])
  - `90` (positions 1-2) is full track data ([p.631][L32515])
- **Follow-up transactions** (void, completion, TOR, cancellation) send only `PAN=YYMM`. They use entry mode `02x` when the original used `90x`. Sources: [p.92][L4314], [p.93][L4351], [p.631][L32518].
- **Card type and Prompt Codes:** Mastercard credit uses Card Type `020` ([p.514][L26398]); only the card number shows it's Mastercard. The Prompt Code is the Transaction Type plus Card Type ([p.538][L27277], [p.539][L27301]):

  | Transaction | Prompt Code |
  |---|---|
  | Purchase/Capture | `0020` |
  | Purchase Reversal | `8020` |
  | Time-out Reversal | `Z020` |
  | Merchandise Return | `7020` |
  | Void of a Merchandise Return | `U020` |
  | Authorization Only | `3020` |
  | Cancellation | `S020` |
  | Balance Inquiry | `E020` |
  | Customer-activated Purchase/Capture | `4020` |
  | Customer-activated Authorization Only | `5020` |
- **How Mastercard sees each transaction:** sales, sale reversals, returns and voids of returns go as Final Authorization. Authorizations, completions and cancellations go as Preauthorization ([p.538][L27249]).
- **Sequence Number (Element 86):** each new request gets a new one. Reversals, TORs and completions reuse the original's ([p.402][L21458], [p.38][L2012]).
- **Approval Number (Element 5):** required on reversals. If it's included in a purchase, the purchase counts as preauthorized and is not sent for authorization again ([p.361][L19617]).
- **Partial Approval Indicator (Element 121):** required on every transaction. `0` means not supported (the default), `1` means supported, `5` means card balance only ([p.433][L22824]).
- **Amounts:** fuel and nonfuel amounts are up to 7 digits for non-Amex cards (8 for Amex), with 2 implied decimals and a minimum of `1` ([p.378][L20376], [p.386][L20713]).
- **Expiry:** the terminal checks the expiry date for credit cards ([p.79][L3822]).
- **Expected responses** ([p.397][L21224]):
  - Element 83 `0` = approved Purchase/Capture
  - `2` = approved Authorization Only
  - `4` = approved with AVS
  - `F` = partial approval
  - `1` = declined
  - `S` = declined, retry
- **Totals effect** (Mastercard/Visa bucket `CC`): a sale adds to count and amount, a reversal subtracts from both, and a return adds to count but subtracts from amount ([p.70][L3515]).

## 4. Problems in the template sheet

1. **Scenario numbering is off by one from row 212.** There is no BR1_TS22. Scenarios BR1_TS23 to BR1_TS36 (rows 212-231) have test-case IDs that use the previous number. For example, Magstripe Return (BR1_TS23) has test cases BR1_TS22_TC1 and BR1_TS22_TC2, and Magstripe Balance Inquiry (BR1_TS31) has BR1_TS30_TC1.
2. **Test cases TC-002314 to TC-002324 are missing** (between BR1_TS7 and BR1_TS8).
3. **Statuses don't match.** Magstripe Return (BR1_TS23) and Magstripe Balance Inquiry (BR1_TS31) are marked `spec_implied`, but the EMV versions are `valid`. ATL105 lists both transactions for credit at a POS ([p.81][L3869]), and swipe is the default card read ([p.79][L3826]). Statuses in the template are the producer's claims, not approvals.
4. **No customer-activated scenarios** (Transaction Types `4`/`5`, such as pay-at-pump swipes), even though ATL105 supports them for credit ([p.81][L3869], [p.37][L1966]).
5. **Test-case IDs repeat IDs from earlier AI runs.** For example, TC-002217 meant different tests in earlier runs. Always pair an ID with the run it came from.

## 5. Open SME items (REVIEW_REQUIRED)

1. **TOR amount after a partial approval.**
   - The credit section says the [amount requested][L3924] (p.82).
   - The [FSA/HRA credit][L4158] (p.87), [debit][L4479] (p.96) and [FSA/HRA debit][L4666] (p.100) sections say the amount approved.
   - 2026-4 has the same conflict.
   - Our [KB note][kb-sequence] records "requested" as confirmed.
   - Affects TC-002238.
2. **TOR retry limit.** §2.3.4 says ["never more than 3 times"][L2545] (p.45), but §2.3.1 says ["three attempts on each available connection route"][L2019] (p.38). Affects TC-002245.
3. **Read and cut `222222`.** Only [variable-cut merchants][L3717] (p.76) can use it, so set that as a precondition for TC-002246.
4. **Expected "declined" results that ATL105 doesn't state.** ATL105 says each of these isn't allowed, but never states the host's reply:
   - TC-002256: reversal of the requested amount after a partial approval ([p.82][L3920])
   - TC-002257: cashback on Mastercard credit ([p.157][L7278])
   - TC-002366: Authorization Only released with a TOR ([p.45][L2550])
   - TC-002367: Authorization Only reversed with code `8` ([p.83][L3938])
   - TC-002368: cancellation that doesn't match the authorization ([p.83][L3938])
5. **TC-002287** (keyed entry before 3 swipes is refused): [§10.1.1.3][L3841] (p.79) only says the terminal "should" ask for the swipe again.
6. **Void of a Merchandise Return (`U`).** The matching rules in Elements 5 and 86 name purchase reversal/void, TOR and Authorization Only Reversal, but not `U`. The follow-up card-data list in §10.1.8.2 ([p.93][L4351]) doesn't include it either. Affects TC-002423.
7. **Partial refunds, multiple partial refunds and refunds above the original amount.** ATL105 has no link to the original sale and no cumulative limit.
8. **Decline reasons** (insufficient credit, lost/stolen card, invalid merchant). ATL105 defines no reason codes; Element 26 allows "any valid Decline Code" ([p.372][L20111]). The BUYPASS decline-code list is needed.
9. **Chargeback, chargeback reversal and network stand-in decline** are outside ATL105. Network or dispute documents are needed to test them.
10. **Duplicate detection for credit.** ATL105 defines no host response for a duplicate.
11. **Refunds under 2026-4.** Appendix X (Online Refund/Refund Authorization, [p.702][L35841]) is "Reserved" in 2026-4 ([2026-4 text][new-L38168]), so refund behaviour changes if the release moves to 2026-4.
12. **Prompt Code length.** The [Appendix B example][L25577] (p.498) shows `020` (3 characters), while Appendices E and G build `0020` (4 characters).
13. **Contactless magstripe.** Decide whether entry mode `91` counts as Magstripe (scenarios BR1_TS4, BR1_TS13, BR1_TS24, BR1_TS32).

## 6. Tests to add where ATL105 already defines the behaviour

| Test | What to check | Source |
|---|---|---|
| Declined | Element 83 `1` with a Decline Code | [p.397][L21224], [p.372][L20111] |
| Issuer timeout | Decline Code `4I` or `6C`, then resubmit | [p.542][L27405] |
| High value | `9999999` ($99,999.99) is accepted; an 8-digit amount isn't allowed for Mastercard | [p.386][L20713] |
| Low value | `1` ($0.01) is accepted; `0` isn't valid | [p.378][L20376] |
| Repeated timeouts | More than 3 in a row on IP marks the line down; a communications test is sent every 30 seconds | [p.38][L1995], [p.57][L3047] |
| Consecutive purchases | Each purchase gets a new Sequence Number | [p.38][L2012] |
| Customer-activated `4020` / `5020` | Only if pay-at-pump is in scope; TORs apply to customer-activated Purchase/Capture | [p.81][L3869], [p.37][L1966] |

## 7. Scope notes

- The contactless magstripe scenarios (BR1_TS4, BR1_TS13, BR1_TS24, BR1_TS32) were not counted as Magstripe.
- The template also has Magstripe tests that the possible-test list doesn't include:
  - Authorization Only (BR1_TS12, TC-002356 to TC-002369)
  - Balance Inquiry (TC-002436)
  - Track 1 when Track 2 fails (TC-002234)
  - RFID-equipped terminal (TC-002235)
  - FSA/HRA healthcare purchases (TC-002252, TC-002253)
  - Auto-close at cut time (TC-002251)
- Row 18 of the Approved Template sheet (BR1_TS2_TC1, TC-002217) is the EMV contactless purchase, not Magstripe.

## 8. ATL105 Magstripe flows beyond the possible-test list

| Flow | ATL105 | In template? |
|---|---|---|
| Authorization Only `3020`, then Completion `0020` with the Approval Number and the same Sequence Number | [p.81][L3869], [p.361][L19617] | Yes: TC-002356 to TC-002365 |
| Authorization Only Reversal / Cancellation `S020` (a TOR isn't allowed for Authorization Only) | [p.83][L3938], [p.45][L2550] | Yes: TC-002359, TC-002362, TC-002368 |
| Balance Inquiry `E020` | [p.81][L3869] | Yes: TC-002436 |
| Customer-activated `4020` / `5020` | [p.81][L3869] | No |
| Late approved response leads to a TOR | [p.41][L2197] | Yes: TC-002242 |
| AVS: an approval stands whatever the AVS result; to refuse the sale, send a Purchase Reversal | [p.84][L3973] | Not for Magstripe (Manual and Credential on File only) |
| Track 1 when Track 2 can't be read | [p.79][L3826] | Yes: TC-002234, TC-002357 |
| Entry-mode rule for terminals with a contactless (RFID) reader | [p.84][L3994] | Yes: TC-002235 |
| Receipts: masked card number, no expiry date, `MC` card type, approval code, `*` for keyed entry | [p.89][L4188], [p.91][L4275] | No |
| Restaurant terminal capture: Authorization Only first, then batch upload as Purchase/Capture with the Approval Number | [p.62][L3255] | No |
| Merchant offline/forced approval: approval numbers from `LA0001`, full track data, forced-approval key disabled by default | [p.59][L3145], [p.46][L2593], [p.93][L4358] | No |
| FSA/HRA healthcare purchase | [p.85][L4018] | Yes: TC-002252, TC-002253 |
| Auto-close at cut time (Card Type `164`) | [p.77][L3744] | Yes: TC-002251 |

## 9. How the review was done

**Sources**
- **ATL105 2026-3:** [PDF][pdf-2026-3], read through its text copy [extracted_text.txt][spec-text]. The `--- PAGE n ---` markers in the text match the PDF page numbers.
- **ATL105 2026-4:** [PDF][pdf-2026-4] and [extracted_text_new.txt][spec-text-new], used only to check whether each cited rule changed. The only change found is Appendix X.
- **Knowledge-base notes:** [appendix-j-pos-entry-mode-training.md][kb-appj], [emv-entry-mode-fallback-sme-tba-note.md][kb-fallback], [sequence-lifecycle-sme-tba-note.md][kb-sequence].
- **Template workbook:** `Approved Template and possible test_cases.xlsx`.

**Method**
1. **Read the workbook** with a read-only script. Excel had the file open, so the script used shared read access; it made no copy and changed nothing.
   - The Approved Template sheet has one business requirement (BR1, MasterCard Credit), 35 scenarios (BR1_TS1 to BR1_TS36, with no TS22) and 230 test cases.
2. **Took the 30 Magstripe items** from column F (rows 6-35) of the Possible Test Cases by Entry sheet.
3. **Matched each item to test-case titles** in BR1_TS3 (purchase), BR1_TS23 (return), BR1_TS6 (chip fallback) and BR1_TS5 (manual entry after failed swipes). BR1_TS12 (Authorization Only) and BR1_TS31 (Balance Inquiry) were checked for extra coverage.
4. **Checked each flow in the spec.** I searched the whole text for its terms: Time-out Reversal, Merchandise return, Void, Totals, Settlement, Decline, timed out, fallback, off-line, stand-in, duplicate, chargeback, reconcil, refund. Then I read the governing sections, the data elements they name (Elements 2, 5, 6, 12, 26, 41, 58, 83, 86, 119, 121) and the appendices they name (B, E, G, H, I, J, K, X).
5. **Marked each flow Yes, Partly or No.** "No" means the search found nothing relevant. For example, "reconcil" has no hits at all, and "chargeback" appears only in the Mastercard protection-period note and the lodging text.
6. **Re-checked each cited rule** in the 2026-4 text.

**Limits**
- This is a document review; nothing was sent to a host.
- The text copy hasn't been visually checked against the PDF tables.
- The template has titles only, so field-level checks need the test data (TD JSON).

## 10. Manual verification steps

1. **Set the scope:** ATL105 2026-3, Mastercard credit (Card Type `020`), entry modes `90x`, `02x` (follow-ups) and `80x` (fallback). Decide whether `91x` is in.
2. **Template pass:** for each row in section 2, search the Approved Template sheet for the test-case ID and confirm the title matches the flow. Record "Missing" where no test case exists.
3. **Spec pass:** open the 2026-3 PDF at the page listed and confirm the rule wording.
4. **Test-data pass:** once test data exists, check Prompt Code, entry mode, card-data format, Sequence Number, Approval Number, Partial Approval Indicator and amount against section 3.
5. **Result pass:** check the expected Element 83, 5, 6 and 26 values and the effect on totals.
6. **Gap log:**
   - A "Yes" or "Partly" flow with no template test case is a template gap.
   - A "No" flow goes to the SME list (section 5) as outside ATL105 scope, not as a missing test.
7. **If the release moves to 2026-4,** redo the refund rows (Appendix X is "Reserved" there).

[pdf-2026-3]: ../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf
[pdf-2026-4]: ../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf
[spec-text]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt
[spec-text-new]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt
[new-L38168]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt#L38168
[kb-appj]: ../regression-artifact-validator/specifications/ATL105/docs/specs/kb/segment-100/appendix-j-pos-entry-mode-training.md
[kb-fallback]: ../regression-artifact-validator/specifications/ATL105/docs/specs/kb/segment-130/emv-entry-mode-fallback-sme-tba-note.md
[kb-sequence]: ../regression-artifact-validator/specifications/ATL105/docs/specs/kb/segment-100/sequence-lifecycle-sme-tba-note.md#L140
[L1959]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L1959
[L1966]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L1966
[L1983]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L1983
[L1995]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L1995
[L2005]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2005
[L2012]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2012
[L2019]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2019
[L2021]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2021
[L2197]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2197
[L2329]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2329
[L2540]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2540
[L2545]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2545
[L2550]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2550
[L2593]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L2593
[L3047]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3047
[L3145]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3145
[L3255]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3255
[L3303]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3303
[L3464]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3464
[L3515]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3515
[L3634]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3634
[L3645]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3645
[L3717]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3717
[L3744]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3744
[L3822]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3822
[L3826]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3826
[L3841]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3841
[L3869]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3869
[L3902]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3902
[L3920]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3920
[L3924]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3924
[L3938]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3938
[L3973]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3973
[L3994]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L3994
[L4018]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4018
[L4158]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4158
[L4188]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4188
[L4275]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4275
[L4314]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4314
[L4351]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4351
[L4358]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4358
[L4479]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4479
[L4666]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L4666
[L7278]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L7278
[L7387]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L7387
[L8250]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L8250
[L8570]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L8570
[L19397]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L19397
[L19617]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L19617
[L19751]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L19751
[L20111]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L20111
[L20376]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L20376
[L20713]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L20713
[L21224]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L21224
[L21458]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L21458
[L22824]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L22824
[L25577]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L25577
[L26398]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L26398
[L27249]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27249
[L27262]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27262
[L27277]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27277
[L27301]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27301
[L27302]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27302
[L27323]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27323
[L27336]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27336
[L27405]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27405
[L27677]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L27677
[L32511]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L32511
[L32515]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L32515
[L32518]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L32518
[L32555]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L32555
[L32559]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L32559
[L33147]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L33147
[L33264]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L33264
[L35841]: ../regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text.txt#L35841
