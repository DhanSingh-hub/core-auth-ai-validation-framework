# Full-run-11_Dec - eca_telecheck_service_check (BR13 BUYPASS ATL105 ECA/ TeleCheck Service Check): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/eca_telecheck_service_check](<../../../Full-run-11_Dec/eca_telecheck_service_check>) - BR `eca_telecheck_service_check` (BR13 BUYPASS ATL105 ECA/ TeleCheck Service Check, build `full-atl105-58fd38e3a8`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

106 TCs (91 positive / 15 negative; 32 multi-step) · 142 test data files · 60 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 106; **status_reasons:** `pending_sme` 106 · `needs_client_input` 58 · `requires_review` 105 (of 106 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 20 of these test cases (status_reasons: `pending_sme` 20 · `needs_client_input` 12 · `requires_review` 20).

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

Rules on 100%: 142/142 test data files and 106/106 test cases evaluated by 112 rules; AI review: 3/3 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**3 defects** (3 test data · 0 test design · 0 BR / scenario) in 20 test cases and 20 test data files; High 2 · Medium 1 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>2</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>3</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
</tbody>
</table>

---

## Defect 1: Totals Request is sent without the merchant password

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 4 · `requires_review` 12<br>**Example:** **TC-005477**<br>**Test case IDs:** TC-005477, TC-005511, TC-005538, TC-005564, TC-005575..TC-005576, TC-005583..TC-005584, TC-005591..TC-005592, TC-005599..TC-005600<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-005477** (BR13_TS1_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005511 (BR13_TS2_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005538 (BR13_TS3_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005564 (BR13_TS4_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005575 (BR13_TS5_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005576 (BR13_TS5_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005583 (BR13_TS6_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005584 (BR13_TS6_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005591 (BR13_TS7_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005592 (BR13_TS7_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005599 (BR13_TS8_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005600 (BR13_TS8_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-005477** (BR13_TS1_TC15) · Positive · running_total<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request; step 2 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005477.step1.purchase.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005477.step1.purchase.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "712051180447849760302025",
      "CardDiscretionaryBlockData": "897597606372623960455073226763789854756135583949772",
      "EncryptedPINBlockData": "2716F8647BE25BA13A7AA3228E0EAB3976BE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054771",
      "ApprovalNumber": "Q4GTLB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T497432033A872458814243175183C540381",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "4488070497",
      "CustomerLastName": "GQUM4UCTAQ7LU3RNKF86V7ZY",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "9429669251",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "PZVNUNGDTYJ9QFSOERHVRSQ60",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

<br>**Step 2 - totals - Totals Request** ([TD-TC-005477.step2.totals.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005477.step2.totals.json>))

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
      "HardwareVersion": "F0ZCH4RN",
      "SoftwareVersion": "XE39BTFU",
      "FirmwareVersion": "VP5VVAGO",
      "SequenceNumber": "054772",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "ECA ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

**What is wrong:** Step 2 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-005477.step2.totals.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005477.step2.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>12</td><td>TC-005477 (step 2), TC-005511 (step 2), TC-005538 (step 2), TC-005564 (step 2), TC-005575 (step 3), TC-005576 (step 2), TC-005583 (step 3), TC-005584 (step 2), TC-005591 (step 3), TC-005592 (step 2), TC-005599 (step 3), TC-005600 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 2: Variable Information Length is not the 3-digit length of its Variable Information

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-005483**<br>**Test case IDs:** TC-005483, TC-005517, TC-005544, TC-005570<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-005483** (BR13_TS1_TC17) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005517 (BR13_TS2_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005544 (BR13_TS3_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005570 (BR13_TS4_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-005483** (BR13_TS1_TC17) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005483.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005483.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "545150668703239876567751",
      "CardDiscretionaryBlockData": "744336180522347612406510875057291290204476887684659",
      "EncryptedPINBlockData": "A1217F0B1250CE433DC76DC1C447AEDBD530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054831",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T351042614A377516545789460978C074783",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "036",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "004",
          "VariableInformationLength": "002",  // ❌ ACTUAL "002" → ✅ EXPECTED: 004  [D-VI-002]
          "VariableInformation": "0984"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-005483.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005483.json>) → `/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-005483, TC-005517, TC-005544, TC-005570</td></tr></tbody></table>

</details>

---

## Defect 3: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-005461**<br>**Test case IDs:** TC-005461, TC-005498, TC-005524, TC-005551<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-005461** (BR13_TS1_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005498 (BR13_TS2_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005524 (BR13_TS3_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005551 (BR13_TS4_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-005461** (BR13_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005461.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005461.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "545150668703239876567751",
      "CardDiscretionaryBlockData": "744336180522347612406510875057291290204476887684659",
      "EncryptedPINBlockData": "A1217F0B1250CE433DC76DC1C447AEDBD530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054611",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T351042614A377516545789460978C074783",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "040",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "039",
          "VariableInformationLength": "008",
          "VariableInformation": "03794155"  // ❌ ACTUAL "03794155" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `03794155` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '03794155' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-005461.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005461.json>) → `/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>03794155</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005461</td></tr><tr><td>2</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>21201174</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005551</td></tr><tr><td>3</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>22777289</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005498</td></tr><tr><td>4</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>46029368</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005524</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

None.

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T232920Z` · 2026-12-12 23:34 UTC
