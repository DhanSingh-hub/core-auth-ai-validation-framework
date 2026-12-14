# Full-run-11_Dec - first_data_loyalty_solutions_loyalty (BR33 BUYPASS ATL105 First Data Loyalty solutions Loyalty): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

<table>
<thead>
<tr>
<th align="left" valign="top">Item</th>
<th align="left" valign="top">Value</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

Run

</td>
<td align="left" valign="top">

[Full-run-11_Dec/first_data_loyalty_solutions_loyalty](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty>) - BR `first_data_loyalty_solutions_loyalty` (BR33 BUYPASS ATL105 First Data Loyalty solutions Loyalty, build `full-atl105-2f73776bbb`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

84 TCs (77 positive / 7 negative; 48 multi-step) · 152 test data files · 52 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 84; **status_reasons:** `pending_sme` 84 · `needs_client_input` 39 · `requires_review` 84 (of 84 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 27 of these test cases (status_reasons: `pending_sme` 27 · `needs_client_input` 16 · `requires_review` 27).

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

**Spec BUYPASS_Platform_ATL105_Message** - BUYPASS Platform ATL105 Message Format Specifications **2026-5** (November 06, 2026; SHA-256 `660DB85A28B4DE4CC7FFF9288A1E1D45BA7D26967BD436C5D713252535CCD43F`); every quoted sentence below was found word for word on the cited PDF page

</td>
</tr>
<tr>
<td align="left" valign="top">

Not used

</td>
<td align="left" valign="top">

ATL105 Reference Compendium; other ATL105 versions (2026-3, 2026-4) and addenda (incl. TransArmor); network, EMV and other product guides (incl. IIN, Petroleum, Conexxus, InComm); earlier defect reports and earlier runs; MANIFEST.json, build_manifest.json, run_set.json, DELIVERY_CONTRACT.md, coverage\, reports\, test_data_meta\ and the generator's own validation/coverage/readiness files

</td>
</tr>
<tr>
<td align="left" valign="top">

Scope

</td>
<td align="left" valign="top">

Request level only: BR, scenarios, test cases and test data JSON. Not in scope: response codes and expected responses, wire conversion by the Provo converter, coverage gaps, the generator's open questions (open items, fact tickets) and a readiness status as a defect in itself (pending/blocked status, awaiting inputs, test cases without test data). Test cases and values that carry a DEV readiness status (pending_sme, needs_client_input, requires_review, blocked_verification) are validated like all others and their defects are reported.

</td>
</tr>
<tr>
<td align="left" valign="top">

How the defects were found

</td>
<td align="left" valign="top">

Rules on 100%: 152/152 test data files and 84/84 test cases evaluated by 142 rules; AI review: 10/10 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**4 defects** (3 test data · 1 test design · 0 BR / scenario) in 27 test cases and 27 test data files; High 2 · Medium 2 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

</td>
</tr>
<tr>
<td align="left" valign="top">

Signs used in the examples

</td>
<td align="left" valign="top">

❌ = the actual value in the test data that breaks the rule · ✅ = the value ATL105 2026-5 requires (written as a comment on the same line) · 🎯 = declared negative-test target (never reported) · bold TC = the worked example

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (Segment 100 Standard Message, Segment 102 Product Code, Segment 105 Totals, Segment 111 Variable Information, Segment 130 EMV, ...). Segment 111 holds small **tables** (Table ID, Length, Data). The **Prompt Code** in Segment 100 is the **Transaction Type** (Appendix G) plus the 3-digit **Card Type** (Appendix E). Every worked example below shows the **complete test data** of the example test case exactly as delivered; the line with the defect carries a comment: ❌ the actual value → ✅ the value ATL105 2026-5 requires.

**Confirmation gates (a candidate is reported only if it passes all of them):**

1. **Spec only** - the rule is a sentence or table row of the ATL105 2026-5 PDF, quoted word for word and machine-verified on the cited page.
2. **Program-aware** - the rule applies only to the card programs, message types, transaction types and step roles it names.
3. **Not an intended violation** - a negative test's own target is never reported.
4. **DEV status does not exempt** - test cases with the DEV status pending_sme, needs_client_input, requires_review or blocked_verification are validated like every other test case. Stand-in values (card number, track, PIN block, EMV data, terminal ID) are judged on format; where ATL105 lists the allowed codes (for example EMVYES / EMVNOT, Card Label) the list is the format. Runtime-linked values (filled from a response at execution) are judged on format and linkage; a relation between amounts is still reported when they provably cancel out (same declared response value on both sides). A placeholder is reported when ATL105 and the message itself determine the value (for example a length); only a placeholder whose value can come from the client alone is listed under "Not defects".
5. **Deterministic and complete** - the same exact condition was evaluated by code on every test case and every test data file.
6. **AI review** - every failure pattern was opened and checked against the cited page; patterns judged false were removed and are listed under "Not defects".

## Defect numbers in this sheet

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">Defect</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Severity</th>
<th align="left" valign="top">Test cases</th>
<th align="left" valign="top">Test data files</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>16</td><td>16</td></tr>
<tr><td>2</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>16</td><td>16</td></tr>
<tr><td>3</td><td><code>D-PRS-008</code> Loyalty Expiration Date is populated although it is reserved for future use</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>4</td><td><code>D-PRG-016</code> Loyalty card information sent on a transaction type that cannot carry it</td><td>Test design defect</td><td>Medium</td><td>7</td><td>7</td></tr>
</tbody>
</table>

---

## Defect 1: Card Label is not a listed code of four characters

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**16 test cases · 16 test data files** (16 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 16 · `needs_client_input` 16 · `requires_review` 16<br>**Example:** **TC-011389**<br>**Test case IDs:** TC-011389..TC-011391, TC-011427..TC-011429, TC-011459..TC-011461, TC-011490..TC-011492, TC-011498, TC-011501, TC-011505, TC-011508<br>

<details><summary>All 16 test cases (ID - name)</summary>

• **TC-011389** (BR33_TS1_TC14) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-011390 (BR33_TS1_TC15) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-011391 (BR33_TS1_TC16) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-011427 (BR33_TS2_TC13) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011428 (BR33_TS2_TC14) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011429 (BR33_TS2_TC15) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011459 (BR33_TS3_TC14) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011460 (BR33_TS3_TC15) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011461 (BR33_TS3_TC16) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011490 (BR33_TS4_TC13) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011491 (BR33_TS4_TC14) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011492 (BR33_TS4_TC15) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011498 (BR33_TS5_TC2) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011501 (BR33_TS6_TC2) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011505 (BR33_TS7_TC2) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011508 (BR33_TS8_TC2) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-011389** (BR33_TS1_TC14) · Positive · running_total<br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Loyalty Card Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Loyalty Card Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Loyalty Card Transaction Request** ([TD-TC-011389.step1.purchase.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011389.step1.purchase.json>))

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "686352442733427899721342",
      "CardDiscretionaryBlockData": "913456556943550671972376679139197708312065527806117",
      "EncryptedPINBlockData": "C33C0F0E769885A09086CCDF52419D374741",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "113891",
      "ApprovalNumber": "4GANRX",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "243651",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "048666",
      "CouponID": "0007576204621072328",
      "CouponAmount": "89430049",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "53069236866106773977492409213499841654",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "8946143415256227137"
    }
  }
}
```

<br>**Step 2 - reversal - Loyalty Card Transaction Request** ([TD-TC-011389.step2.reversal.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011389.step2.reversal.json>))

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "686352442733427899721342",
      "CardDiscretionaryBlockData": "913456556943550671972376679139197708312065527806117",
      "EncryptedPINBlockData": "BC995B43B7744E70905999A5AB7300F8F11A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "113891",
      "ApprovalNumber": "6102BJ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "223148",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "096493",
      "CouponID": "9422625238158071494",
      "CouponAmount": "29898323",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "79920919280394052816912218316413084032",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "9429507023683129641"
    }
  }
}
```

<br>**Step 3 - totals - Totals Request** ([TD-TC-011389.step3.totals.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011389.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "AINVYAM6",
      "SoftwareVersion": "3M8ZURI5",
      "FirmwareVersion": "IM6RM15J",
      "SequenceNumber": "113892",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "4506",  // ❌ ACTUAL "4506" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `4506` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '4506' is not a Card Label code<br><br>**Check by hand:** [TD-TC-011389.step3.totals.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011389.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 16 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0243</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011459 (step 3)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0271</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011428 (step 3)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0897</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011505 (step 2)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0907</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011498 (step 2)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1555</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011461 (step 2)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1734</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011390 (step 3)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2061</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011501 (step 2)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2166</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011391 (step 2)</td></tr><tr><td>9</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>3939</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011492 (step 2)</td></tr><tr><td>10</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4506</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011389 (step 3)</td></tr><tr><td>11</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4534</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011460 (step 3)</td></tr><tr><td>12</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4948</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011508 (step 2)</td></tr><tr><td>13</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5798</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011427 (step 3)</td></tr><tr><td>14</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6377</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011491 (step 3)</td></tr><tr><td>15</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6590</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011429 (step 2)</td></tr><tr><td>16</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9866</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-011490 (step 3)</td></tr></tbody></table>

</details>

---

## Defect 2: Totals Request is sent without the merchant password

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**16 test cases · 16 test data files** (16 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 16 · `needs_client_input` 16 · `requires_review` 16<br>**Example:** **TC-011389**<br>**Test case IDs:** TC-011389..TC-011391, TC-011427..TC-011429, TC-011459..TC-011461, TC-011490..TC-011492, TC-011498, TC-011501, TC-011505, TC-011508<br>

<details><summary>All 16 test cases (ID - name)</summary>

• **TC-011389** (BR33_TS1_TC14) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-011390 (BR33_TS1_TC15) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-011391 (BR33_TS1_TC16) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-011427 (BR33_TS2_TC13) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011428 (BR33_TS2_TC14) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011429 (BR33_TS2_TC15) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011459 (BR33_TS3_TC14) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011460 (BR33_TS3_TC15) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011461 (BR33_TS3_TC16) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011490 (BR33_TS4_TC13) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011491 (BR33_TS4_TC14) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011492 (BR33_TS4_TC15) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011498 (BR33_TS5_TC2) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011501 (BR33_TS6_TC2) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011505 (BR33_TS7_TC2) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-011508 (BR33_TS8_TC2) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-011389** (BR33_TS1_TC14) · Positive · running_total<br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Loyalty Card Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Loyalty Card Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Loyalty Card Transaction Request** ([TD-TC-011389.step1.purchase.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011389.step1.purchase.json>))

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "686352442733427899721342",
      "CardDiscretionaryBlockData": "913456556943550671972376679139197708312065527806117",
      "EncryptedPINBlockData": "C33C0F0E769885A09086CCDF52419D374741",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "113891",
      "ApprovalNumber": "4GANRX",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "243651",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "048666",
      "CouponID": "0007576204621072328",
      "CouponAmount": "89430049",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "53069236866106773977492409213499841654",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "8946143415256227137"
    }
  }
}
```

<br>**Step 2 - reversal - Loyalty Card Transaction Request** ([TD-TC-011389.step2.reversal.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011389.step2.reversal.json>))

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "686352442733427899721342",
      "CardDiscretionaryBlockData": "913456556943550671972376679139197708312065527806117",
      "EncryptedPINBlockData": "BC995B43B7744E70905999A5AB7300F8F11A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "113891",
      "ApprovalNumber": "6102BJ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "223148",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "096493",
      "CouponID": "9422625238158071494",
      "CouponAmount": "29898323",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "79920919280394052816912218316413084032",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "9429507023683129641"
    }
  }
}
```

<br>**Step 3 - totals - Totals Request** ([TD-TC-011389.step3.totals.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011389.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",  // ❌ ACTUAL "" → ✅ EXPECTED: merchant password: up to 6 digits, right-aligned with spaces to 6  [D-TOT-010]
      "TotalsDate": "111111",
      "HardwareVersion": "AINVYAM6",
      "SoftwareVersion": "3M8ZURI5",
      "FirmwareVersion": "IM6RM15J",
      "SequenceNumber": "113892",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "4506",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-011389.step3.totals.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011389.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 16 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>16</td><td>TC-011389 (step 3), TC-011390 (step 3), TC-011391 (step 2), TC-011427 (step 3), TC-011428 (step 3), TC-011429 (step 2), TC-011459 (step 3), TC-011460 (step 3), TC-011461 (step 2), TC-011490 (step 3), TC-011491 (step 3), TC-011492 (step 2), TC-011498 (step 2), TC-011501 (step 2), TC-011505 (step 2), TC-011508 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 3: Loyalty Expiration Date is populated although it is reserved for future use

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `requires_review` 4<br>**Example:** **TC-011378**<br>**Test case IDs:** TC-011378, TC-011418, TC-011449, TC-011481<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-011378** (BR33_TS1_TC4) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Loyalty Card Data Segment → approved<br>• TC-011418 (BR33_TS2_TC4) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Loyalty Card Data Segment → approved (support to confirm)<br>• TC-011449 (BR33_TS3_TC4) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional Loyalty Card Data Segment → approved (support to confirm)<br>• TC-011481 (BR33_TS4_TC4) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional Loyalty Card Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-008` · Medium

</td>
<td align="left" valign="top">

**Field 11 (Expiration Date) of the Loyalty Card Data Segment is reserved for future use and is sent empty.**<br><br>**Why this is a defect:** 2026-5 notes that this data element is reserved for future use; when populated it would be MMYY, but the values sent are not valid MMYY dates.<br><br>**Effect:** The request carries data the host does not expect, with invalid month values.<br><br>**Fix:** Leave Expiration Date empty (keep its Field Separator).<br><br>**Review:** ❌ confirmed - The Loyalty Expiration Date, reserved for future use (p.239), is filled with values that are not valid MMYY dates (p.449).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.239 (12-22)**, 12.7 Loyalty Card Data Segment: "This data element is reserved for future use." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=239>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.449 (13-109)**, 13.2 Element 146 Expiration Date: "Variable length of 4 digits (MMYY)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=449>)

</td>
<td align="left" valign="top">

**Worked example - TC-011378** (BR33_TS1_TC4) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Loyalty Card Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Loyalty Card Transaction Request<br>**Step 1 - purchase - Loyalty Card Transaction Request** ([TD-TC-011378.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011378.json>))

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "014101097715555735030480",
      "CardDiscretionaryBlockData": "483120556252727951796522049001257328352324823852484",
      "EncryptedPINBlockData": "7B6C21D41927B73A97D0CDA87060D37751FB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "113781",
      "ApprovalNumber": "EWJO1L",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "164",
      "LoyaltyProgramID": "952249",
      "LoyaltyAccountNumber": "877971220535563204792851",
      "PointstoRedeem": "280778",
      "CouponID": "1953227481757723232",
      "CouponAmount": "94214483",
      "UpdateCode": "A",
      "StreetAddress": "48146",
      "PhoneNumberLoyalty": "8932201625",
      "ExpirationDate": "8513",  // ❌ ACTUAL "8513" → ✅ EXPECTED: (empty) - reserved for future use  [D-PRS-008]
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "08331358886218546635567962179746169303",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "8118602509591055728"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → ExpirationDate**<br>• **Actual** = `8513` ❌<br>• **Expected** = (empty) - reserved for future use ✅<br>• **Note**: 8513 is not a valid MMYY date either<br><br>**Check by hand:** [TD-TC-011378.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011378.json>) → `/Loyalty Card Transaction Request/Loyalty Card Data Segment/ExpirationDate` → [PDF p.239](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=239>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-PRS-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Loyalty Card Transaction Request/Loyalty Card Data Segment/ExpirationDate</code></td><td><code>6516</code></td><td>(empty) - reserved for future use</td><td>1</td><td>TC-011418</td></tr><tr><td>2</td><td><code>/Loyalty Card Transaction Request/Loyalty Card Data Segment/ExpirationDate</code></td><td><code>7629</code></td><td>(empty) - reserved for future use</td><td>1</td><td>TC-011449</td></tr><tr><td>3</td><td><code>/Loyalty Card Transaction Request/Loyalty Card Data Segment/ExpirationDate</code></td><td><code>8040</code></td><td>(empty) - reserved for future use</td><td>1</td><td>TC-011481</td></tr><tr><td>4</td><td><code>/Loyalty Card Transaction Request/Loyalty Card Data Segment/ExpirationDate</code></td><td><code>8513</code></td><td>(empty) - reserved for future use</td><td>1</td><td>TC-011378</td></tr></tbody></table>

</details>

---

## Defect 4: Loyalty card information sent on a transaction type that cannot carry it

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `requires_review` 7<br>**Example:** **TC-011396**<br>**Test case IDs:** TC-011396..TC-011402<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-011396** (BR33_TS1_TC17) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-011397 (BR33_TS1_TC18) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-011398 (BR33_TS1_TC19) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-011399 (BR33_TS1_TC20) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-011400 (BR33_TS1_TC21) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-011401 (BR33_TS1_TC22) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-011402 (BR33_TS1_TC23) - BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-016` · Medium

</td>
<td align="left" valign="top">

**The Loyalty Card Data Segment accompanies only Purchase/Capture, Purchase Reversal and Time-out Reversal requests (besides the loyalty functions themselves).**<br><br>**Why this is a defect:** 2026-5 lists Purchase/Capture, Purchase Reversal and Time-out Reversal as the point-of-sale transactions that can include loyalty card information.<br><br>**Effect:** The loyalty data travels on a transaction that cannot carry it, so the loyalty behaviour under test is undefined.<br><br>**Fix:** Remove the loyalty segment from these steps or use a supported transaction type.<br><br>**Review:** ❌ confirmed - Loyalty card data is sent on Authorization Only, Mail/Phone, Merchandise Return, Cancellation, Balance Inquiry and Account Verification; 10.9.2 (p.135) allows it only on Purchase/Capture, Purchase Reversal and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.135 (10-56)**, 10.9.2 Supported Transaction Types: "The following point-of-sale transactions can include loyalty card information:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=135>)

</td>
<td align="left" valign="top">

**Worked example - TC-011396** (BR33_TS1_TC17) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Loyalty Card Transaction Request<br>**Step 1 - moto_purchase - Loyalty Card Transaction Request** ([TD-TC-011396.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011396.json>))

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "040"
      },
      "AccountNumber": "348194138807148608357400",
      "CardDiscretionaryBlockData": "396664920544022785598353211364145039686897865777228",
      "EncryptedPINBlockData": "70CC7F385504FF3E44330DE5CF2D3EA80893",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "113961",
      "ApprovalNumber": "EWJO1L",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",  // ❌ ACTUAL "108" → ✅ EXPECTED: no Loyalty Card Data Segment on this transaction type  [D-PRG-016]
      "SegmentLength": "120",
      "LoyaltyProgramID": "952249",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "280778",
      "CouponID": "1953227481757723232",
      "CouponAmount": "94214483",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "09469647780091106633378318448962481359",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "8118602509591055728"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → SegmentType**<br>• **Actual** = `108` ❌<br>• **Expected** = no Loyalty Card Data Segment on this transaction type ✅<br>• **Note**: Transaction Type Mail/Phone Purchase<br><br>**Check by hand:** [TD-TC-011396.json](<../../../Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011396.json>) → `/Loyalty Card Transaction Request/Loyalty Card Data Segment/SegmentType` → [PDF p.135](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=135>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-PRG-016 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Loyalty Card Transaction Request/Loyalty Card Data Segment/SegmentType</code></td><td><code>108</code></td><td>no Loyalty Card Data Segment on this transaction type</td><td>7</td><td>TC-011396, TC-011397, TC-011398, TC-011399, TC-011400, TC-011401, TC-011402</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

None.

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011504Z` · 2026-12-13 01:15 UTC
