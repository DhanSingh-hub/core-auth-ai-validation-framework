# Full-run-11_Dec - comdata_fleet_fleet (BR31 BUYPASS ATL105 COMDATA Fleet Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/comdata_fleet_fleet](<../../../Full-run-11_Dec/comdata_fleet_fleet>) - BR `comdata_fleet_fleet` (BR31 BUYPASS ATL105 COMDATA Fleet Fleet, build `full-atl105-9ce2e598bf`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

243 TCs (218 positive / 25 negative; 104 multi-step) · 3 test data files · 108 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 3 · `blocked_no_test_data` 240; **status_reasons:** `pending_sme` 243 · `needs_client_input` 243 · `requires_review` 240 · `blocked_verification` 240 · `blocked_no_test_data` 240 (of 243 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 1 of these test cases (status_reasons: `pending_sme` 1 · `needs_client_input` 1).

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

Rules on 100%: 3/3 test data files and 243/243 test cases evaluated by 142 rules; AI review: 2/2 failure patterns reviewed; 240 test case(s) have no test data file (readiness, not reported)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**2 defects** (1 test data · 1 test design · 0 BR / scenario) in 1 test cases and 1 test data files; High 2 · Medium 0 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>2</td><td><code>D-DSN-005</code> Negative test does not actually break the constraint it targets</td><td>Test design defect</td><td>High</td><td>1</td><td>1</td></tr>
</tbody>
</table>

---

## Defect 1: Track 2 data is longer than 37 characters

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-010952**<br>**Test case IDs:** TC-010952<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-010952** (BR31_TS70_TC1) - BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only Required field Product Code sent empty → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-010952** (BR31_TS70_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only Required field Product Code sent empty → declined (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MAGSTRIPE; step 1 None (Transaction Type None, entry mode None) → Financial Transaction Request<br>**Step 1 -  - Financial Transaction Request** ([TD-TC-010952.json](<../../../Full-run-11_Dec/comdata_fleet_fleet/test_data/TD-TC-010952.json>)) 🎯 negative target: Product Code Data Segment/ProductCode

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "127",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "053"
      },
      "AccountNumber": "101961489654974073668572",
      "CardDiscretionaryBlockData": "017006656129780421597288491433742626395727444060248",  // ❌ ACTUAL "017006656129780421597288491433742626395727444060248" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "109521",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5683394261",
      "JobNumber": "4328996703",
      "DriverIdentificationNumber": "4996731176",
      "FleetEmployeeNumber": "7741752442",
      "License": "0724263853",
      "JobID": "198710916079",
      "Department": "155072552082",
      "CustomerData": "881538334374",
      "UserID": "343388583800",
      "VehicleID": "82633756",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `017006656129780421597288491433742626395727444060248` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-010952.json](<../../../Full-run-11_Dec/comdata_fleet_fleet/test_data/TD-TC-010952.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>017006656129780421597288491433742626395727444060248</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010952</td></tr></tbody></table>

</details>

---

## Defect 2: Negative test does not actually break the constraint it targets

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-010952**<br>**Test case IDs:** TC-010952<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-010952** (BR31_TS70_TC1) - BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only Required field Product Code sent empty → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-005` · High

</td>
<td align="left" valign="top">

**The value a negative test sends for its declared target must really break the declared 2026-5 constraint (length, empty, character type, missing field or missing segment).**<br><br>**Why this is a defect:** 2026-5 Chapter 13 fixes each element's character type and maximum length; a negative test only tests that limit if the sent value is outside it.<br><br>**Effect:** The negative test sends a valid request and cannot prove the host rejects the targeted violation.<br><br>**Fix:** Change the target value in the test data so it breaks the declared 2026-5 limit, or correct the declared violation.<br><br>**Review:** ❌ confirmed - The negative test's declared target is not present in the test data, so the test does not contain its own negative condition.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.361 (13-21)**, 13.2 element information legend: "Maximum data length in bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=361>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-010952** (BR31_TS70_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only Required field Product Code sent empty → declined (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MAGSTRIPE; step 1 None (Transaction Type None, entry mode None) → Financial Transaction Request<br>**Step 1 -  - Financial Transaction Request** ([TD-TC-010952.json](<../../../Full-run-11_Dec/comdata_fleet_fleet/test_data/TD-TC-010952.json>)) 🎯 negative target: Product Code Data Segment/ProductCode

```jsonc
{
  "Financial Transaction Request": {  // ❌ MISSING  → ✅ EXPECTED: present and ""
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "127",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "053"
      },
      "AccountNumber": "101961489654974073668572",
      "CardDiscretionaryBlockData": "017006656129780421597288491433742626395727444060248",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "109521",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5683394261",
      "JobNumber": "4328996703",
      "DriverIdentificationNumber": "4996731176",
      "FleetEmployeeNumber": "7741752442",
      "License": "0724263853",
      "JobID": "198710916079",
      "Department": "155072552082",
      "CustomerData": "881538334374",
      "UserID": "343388583800",
      "VehicleID": "82633756",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 ** → **<br>• **Actual** = `(absent)` ❌<br>• **Expected** = present and "" ✅<br>• **Note**: Product Code: declared deliberate_violation_empty is not present in the test data<br><br>**Check by hand:** [TD-TC-010952.json](<../../../Full-run-11_Dec/comdata_fleet_fleet/test_data/TD-TC-010952.json>) → `/Financial Transaction Request/Product Code Data Segment` → [PDF p.361](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=361>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-005 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment</code></td><td><code>(absent)</code></td><td>present and ""</td><td>1</td><td>TC-010952</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

None.

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011444Z` · 2026-12-13 01:14 UTC
