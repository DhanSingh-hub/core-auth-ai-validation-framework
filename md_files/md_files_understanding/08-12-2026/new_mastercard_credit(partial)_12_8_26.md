# New MasterCard Credit Partial Run ATL105 (New 11, 08-12-2026): Defect Summary (ATL105 2026-4)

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

Run analysed

</td>
<td align="left" valign="top">

`C:\Users\F5H46GZ\OneDrive - Fiserv Corp\Documents\8_12_2026_partial_run\New 11\mastercard_credit` (partial run; the `New 11` folder also holds 10 other network folders, not covered here)

</td>
</tr>
<tr>
<td align="left" valign="top">

BRs summarised

</td>
<td align="left" valign="top">

**BR3 MasterCard Credit** (requirement `BR-12B94100`; display ids start `BR1_…`) + the shared part **BROP Terminal & Host Operations** delivered inside it (`mastercard_credit\terminal_and_host_operations`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases

</td>
<td align="left" valign="top">

BR3: `test_cases\test_cases.jsonl` - **585 TCs** (564 `pending_sme`, 21 `blocked_verification`). BROP: **128 TCs** (43 host, 85 device)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

BR3: **1,028 files**; every TC reference resolves (1,028 legs opened); the TC inline request equals the file for Prompt Code / Account Number / Nonfuel Amount / Sequence / Approval Number in every leg, except Account Number in 65 issuer-outcome legs (inline empty). BROP: **45 files**

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

BUYPASS Platform ATL105 Message Format Specifications **2026-4** (October 09, 2026). Page numbers are PDF pages of `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf`

</td>
</tr>
<tr>
<td align="left" valign="top">

Not used

</td>
<td align="left" valign="top">

No comparison with any earlier run. The ATL105 compendium, the knowledge base and the earlier `md_files` sheets were **not** used as a source; every quote below was checked against the text of its 2026-4 PDF page. Coverage gaps, points for SME confirmation and test-card open items are left out of this report

</td>
</tr>
<tr>
<td align="left" valign="top">

Framework knowledge applied

</td>
<td align="left" valign="top">

`regression-artifact-validator` trained test-data rules run on every TC; each finding used here was re-checked against the 2026-4 text. Not used (false positives): State Code `00` (deliberate, p.583); Card Label `AO  ` in 10 authorization-only Totals - valid (Element 13 p.373, §12.6 p.237), also flagged by the run's own audit `CONF_G1_CARD_LABEL`; `MESSAGE_TYPE` on non-financial BROP messages

</td>
</tr>
<tr>
<td align="left" valign="top">

Build

</td>
<td align="left" valign="top">

`mastercard_credit-6a326c2058`, run_id `20261208T121336020668Z`, spec_version in the run `2026-5`, state `CANDIDATE`

</td>
</tr>
<tr>
<td align="left" valign="top">

Evidence

</td>
<td align="left" valign="top">

Not stored in this folder (md files only); the full TC list per row and the check scripts are available on request

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 102** Product Code, **Segment 105** Totals, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The **Prompt Code** in Segment 100 = 1-character Transaction Type (Appendix G) + 3-character Card Type (Appendix E; `020` = Credit, p.521). A multi-step flow has one file per step (`TD-TC-<id>.step<n>.<role>.json`). Signs: ❌ = defect in this field, ⚠️ = open item (client value), ✅ = checked and correct, ❌→✅ = corrected value.

**Program scope:** every rule is applied only to MasterCard credit (BR3) or to the message type it describes (BROP). Values the run declares as stand-ins (`test_data_meta\<file>.meta.json` → `valueSubstitutions`) are open items, not defects, unless they break the element's own layout or a value ATL105 itself fixes.

**What the row groups mean** (inside every BR the rows are ordered by these groups):

<table>
<thead>
<tr>
<th align="left" valign="top">Group</th>
<th align="left" valign="top">Meaning</th>
<th align="left" valign="top">Who acts</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**Test data defect**

</td>
<td align="left" valign="top">

the message itself breaks the spec

</td>
<td align="left" valign="top">

Generator team fixes the test data

</td>
</tr>
<tr>
<td align="left" valign="top">

**Test design / labelling defect**

</td>
<td align="left" valign="top">

the TC is built, scoped or labelled wrongly (negative with no or several violations, no spec basis, request identical to a positive)

</td>
<td align="left" valign="top">

Generator team fixes the TC

</td>
</tr>
<tr>
<td align="left" valign="top">

**Open item: waiting for client value**

</td>
<td align="left" valign="top">

the field holds a declared stand-in until the client supplies the real value

</td>
<td align="left" valign="top">

Client

</td>
</tr>
<tr>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

TC statuses that stop execution

</td>
<td align="left" valign="top">

All of the above

</td>
</tr>
</tbody>
</table>

*Validator (framework) false positives* are not a group here; those found are listed in the header.

## Summary

- **BR3 MasterCard Credit**: **585 TCs**, **1,028 test-data files**. **BROP Terminal & Host Operations**: **128 TCs**, **45 files**.
- **16 defect rows** (S.No 1-16): **6** test data defects, **4** test design / labelling defects, **4** open items waiting for client values, **2** execution-readiness rows.
- Checked and correct (BR3): Segment 100 and 111 lengths, Number of Segments and table lengths in every file; Card Type `020`; Partial Approval Indicator `1` (Element 121 p.440: *Required on all transactions*); Segment 102 Quantity × Unit Price = Product Amount in 134 of 134 files; Totals Card Label `CC` / `AO`; Totals of purchase, reversal, Mail/Phone and authorization ± cancellation flows.
- Checked and correct (BROP): Segment 105, 109, 116, 118, 119 and 132 lengths and fixed-length fields (Elements 176/177 35 digits, 178 60 characters, p.472-473); Moneris SPDH Header 48 characters (p.202); TC-004058 (load flag not set, p.190) states its host condition; Information Byte `?` and fixed positions of the download requests (§11.7, p.190-202); Totals Date codes (Element 105 p.419); `++` / `+*` Device Types.
- The main problems are **EMV Segment 130 content**, **card data in follow-on steps** (full Track 2 or MMYY instead of YYMM), **completions missing from the totals**, **negatives** (extra violations, no stated rule, or identical to a positive), **short fixed-length fields in Segments 118/119 and the Moneris request**, and **no TC being executable** yet.

### Key findings across the run

**BR3 - MasterCard Credit**

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Pattern</th>
<th align="left" valign="top">Group</th>
<th align="left" valign="top">TCs</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

Every EMV chip request sends 984 random characters as EMV Additional Information instead of the EMV Table Data value `EMVYES` / `EMVNOT`.

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

**145 TCs / 149 TD files** - every file with Segment 130

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

EMV Chip Data is 999 random decimal digits: no Tag/Length/Value items, no AID.

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

**145 TCs / 149 TD files**

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

Reversals, time-out reversals, completions, cancellations and voids copy the original's full Track 2 data (expiry, service code and discretionary data) into Card Discretionary Block Data instead of the expiry only.

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

**183 TCs / 213 follow-on files**

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

After a keyed, credential-on-file or fallback-to-manual original, the follow-on step copies the original's MMYY expiry instead of sending it in the YYMM storage format.

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

**126 TCs / 144 follow-on files**

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

After an Authorization Only and its completion, the Totals Request counts the completion but with amount `00000000` and Grand Total `00000000`.

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

**10 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

Negative TCs that should break exactly one rule break two or more

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

**100 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

82 negative TCs expect a decline or an issuer decision but do not say which spec rule makes the request fail.

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

**82 TCs** (48 'already closed' + 30 issuer-decline + 4 decision-table)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

Mail/Phone Authorization Only sent with a card-present entry mode is expected to be declined, but no ATL105 sentence says so.

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

**6 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

Every request uses a generated Terminal Identifier, not one set up at BUYPASS.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**585 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

Optional segments are left out because the merchant's capabilities are not known.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**115 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

Hardware, Software and Firmware Version in the Totals Request are random strings.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**74 TCs** (every Totals Request)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

No TC of the run is executable yet.

</td>
<td align="left" valign="top">

Execution readiness blocker

</td>
<td align="left" valign="top">

**All 585 TCs**

</td>
</tr>
</tbody>
</table>

**BROP - Terminal & Host Operations**

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Pattern</th>
<th align="left" valign="top">Group</th>
<th align="left" valign="top">TCs</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

The financial step of the download flow carries the same EMV faults as S.No 1-2

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

**1 TC**

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

15 negative TCs send exactly the same request as a positive TC

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

**15 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

Every request uses a generated Terminal Identifier, and Hardware / Software / Firmware Versions are random strings.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**42 TCs** (every host TC with test data)

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

Only 5 TCs are `ready`.

</td>
<td align="left" valign="top">

Execution readiness blocker

</td>
<td align="left" valign="top">

**All 128 TCs**

</td>
</tr>
</tbody>
</table>

## Defects per BR

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network / program</th>
<th align="left" valign="top">TCs</th>
<th align="left" valign="top">TD files</th>
<th align="left" valign="top">S.No range</th>
<th align="left" valign="top">Test data</th>
<th align="left" valign="top">Design / labelling</th>
<th align="left" valign="top">Open items (client)</th>
<th align="left" valign="top">Readiness</th>
<th align="left" valign="top">Total rows</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**BR3**

</td>
<td align="left" valign="top">

MasterCard Credit

</td>
<td align="left" valign="top">

585

</td>
<td align="left" valign="top">

1,028

</td>
<td align="left" valign="top">

1-12

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**BROP**

</td>
<td align="left" valign="top">

Terminal & Host Operations (shared part)

</td>
<td align="left" valign="top">

128

</td>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

13-16

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

4

</td>
</tr>
</tbody>
</table>

## Defect table

Each BR has its own table; S.No continues from one BR to the next. Column 2 lists the TCs (ranges for long lists). Column 5 walks through one real test-data file.

### BR3 - MasterCard Credit (S.No 1-12)

Folder `New 11\mastercard_credit` · 585 TCs · 1,028 test-data files · build `mastercard_credit-6a326c2058`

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

**145 TCs / 149 TD files** - every file with Segment 130<br>TC-001061 to TC-001067 (7 TCs)<br>TC-001069 to TC-001091 (23 TCs)<br>TC-001093 to TC-001107 (15 TCs)<br>TC-001281 to TC-001295 (15 TCs)<br>TC-001297 to TC-001313 (17 TCs)<br>TC-001315 to TC-001316 (2 TCs)<br>TC-001449 to TC-001455 (7 TCs)<br>TC-001457 to TC-001464 (8 TCs)<br>TC-001466<br>TC-001515 to TC-001516 (2 TCs)<br>… 14 more ranges (full TC list available on request)<br>(each → `TD-TC-<id>.json` or its `step1` file)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV Additional Information not in Appendix T layout)

</td>
<td align="left" valign="top">

**Every EMV chip request sends 984 random characters as EMV Additional Information instead of the EMV Table Data value `EMVYES` / `EMVNOT`.**<br><br>**Element 118 EMV Additional Information** (p.439): *"When EMV Additional Information Indicator has a value of 001, EMV table data is included here."*<br><br>**Appendix T EMV Table Data** (p.701): Table ID `001`, *Len.: 6*; *"EMVYES This code indicates that the device is able to receive EMV Table Data."* *"EMVNOT This code indicates that the device is unable to receive EMV Table Data."*<br><br>In every file: Indicator `001`, Length `984`, data = random upper-case letters and digits. The sidecar (`test_data_meta\<file>.meta.json`) does **not** list this field in `valueSubstitutions`: it is not a declared stand-in. The Segment 130 Segment Length is calculated with these characters.<br><br>**Fix:** send Indicator `001`, Length `006`, Information `EMVYES` and recalculate the Segment 130 length.

</td>
<td align="left" valign="top">

**Test case:** **TC-001061** (BR1_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** the basic EMV contact chip purchase, approved.<br><br>**File:** `TD-TC-001061.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5193551182961217`; **Card Discretionary Block Data** = `300620102903748` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `010611` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `087110981577386682953891…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `XPXZRQBX814S3CAQ0ZNJ63H6…` (984 characters) ❌ (S.No 1)<br><br>**Step 5: What is wrong.** **EMV Additional Information** = 984 random characters; for Indicator `001` Appendix T allows only `EMVYES` / `EMVNOT` (6 characters).<br><br>**Step 6: Corrected version.** Indicator `001` ✅, Length `006` ❌→✅, Information `EMVYES` ❌→✅; Segment 130 length recalculated ❌→✅.

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**145 TCs / 149 TD files**<br>TC-001061 to TC-001067 (7 TCs)<br>TC-001069 to TC-001091 (23 TCs)<br>TC-001093 to TC-001107 (15 TCs)<br>TC-001281 to TC-001295 (15 TCs)<br>TC-001297 to TC-001313 (17 TCs)<br>TC-001315 to TC-001316 (2 TCs)<br>TC-001449 to TC-001455 (7 TCs)<br>TC-001457 to TC-001464 (8 TCs)<br>TC-001466<br>TC-001515 to TC-001516 (2 TCs)<br>… 14 more ranges (full TC list available on request)<br>Knock-on in the same files: EMV Chip Data Length, EMV Card Sequence Number (143 TCs), Segment 130 length

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV Chip Data stand-in is not TLV chip data)

</td>
<td align="left" valign="top">

**EMV Chip Data is 999 random decimal digits: no Tag/Length/Value items, no AID.** The run declares it an awaiting client value (`valueSubstitutions` → `awaiting_client_value`), but the delivery contract (`DELIVERY_CONTRACT.md`) requires a stand-in *of the element's own layout*, and this one is not.<br><br>**Element 190 EMV Chip Data** (p.478): *"All fields after the table length are in binary format."* *"Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)."*<br>**Appendix R** (p.697) shows the layout: a BCD length, then TLVs such as `9F06` AID, `9F02` amount, `9F26` cryptogram.<br><br>**Element 188 EMV Card Sequence Number** (p.477): *"Three spaces if EMV Tag 5F34 is not provided by the EMV chip card"*. The files send `025` although the chip data has no Tag 5F34.<br><br>Because the chip data is not TLV, **EMV Chip Data Length** `999` and the **Segment 130 length** cannot be right either.<br><br>**Fix:** a format-valid TLV stand-in (BCD length + TLVs incl. `9F06`, no `5A`/`57`), Element 188 matching Tag 5F34, Element 189 and the Segment 130 length recalculated; replace with real kernel data when the client supplies it.

</td>
<td align="left" valign="top">

**Test case:** **TC-001085** (BR1_TS2_TC1)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved"*<br><br>**Goal:** a basic EMV contactless purchase.<br><br>**File:** `TD-TC-001085.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5185233337908936`; **Card Discretionary Block Data** = `301020119394871` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `010851` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `071` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `486204849351735235227275…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `EAMHC50ODTH426QT444W3CJR…` (984 characters) ❌ (S.No 1)<br><br>**Step 5: What is wrong.** **EMV Chip Data** has no TLV structure and no Tag `9F06`/`84` (Element 190, p.478); **EMV Card Sequence Number** `025` with no Tag 5F34 in the data (Element 188, p.477); Element 189 and the Segment 130 length follow from the invalid data. ❌<br><br>**Step 6: Corrected version.** A TLV stand-in (e.g. `9F06` `A0000000041010`, `5F34`, `9F02`, `9F26`, `82`, `9F36`, `9F37`, `95`, `9C`, `9F10`) with Element 189 = its byte length, Element 188 = Tag 5F34, Segment 130 length recalculated. ❌→✅

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**183 TCs / 213 follow-on files**<br>TC-001064 to TC-001067 (4 TCs)<br>TC-001071 to TC-001073 (3 TCs)<br>TC-001075 to TC-001078 (4 TCs)<br>TC-001088 to TC-001091 (4 TCs)<br>TC-001094 to TC-001096 (3 TCs)<br>TC-001098 to TC-001101 (4 TCs)<br>TC-001111 to TC-001114 (4 TCs)<br>TC-001121 to TC-001123 (3 TCs)<br>TC-001125 to TC-001128 (4 TCs)<br>TC-001139 to TC-001142 (4 TCs)<br>… 35 more ranges (full TC list available on request)<br>Entry modes: `EMV_CONTACT` (39), `EMV_CONTACTLESS` (39), `MAGSTRIPE` (35), `CONTACTLESS_MAGSTRIPE` (35), `CONTACTLESS_MOBILE` (35)

</td>
<td align="left" valign="top">

**Test data defect**<br>(follow-on step carries full Track 2 data)

</td>
<td align="left" valign="top">

**Reversals, time-out reversals, completions, cancellations and voids copy the original's full Track 2 data (expiry, service code and discretionary data) into Card Discretionary Block Data instead of the expiry only.**<br><br>**§10.1.1.2 Track Support** (p.81): *"All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."*<br>**§10.1.8.1** (p.94): *"The merchant device must not store full magnetic stripe data."*<br>**§10.1.8.2** (p.94): *"The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."*<br><br>Follow-on steps affected: completion (58), timeout_reversal (45), cancellation (45), reversal (30), void_return (30), void (5).<br><br>**Fix:** in every follow-on step send only the expiry YYMM (the first 4 characters of the original's Card Discretionary Block Data) and recalculate the Segment 100 length.

</td>
<td align="left" valign="top">

**Test case:** **TC-001111** (BR1_TS3_TC4)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br><br>**Goal:** swipe purchase, then its Purchase Reversal.<br><br>**File:** `TD-TC-001111.step1.purchase.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5182320509357431`; **Card Discretionary Block Data** = `270610151089938` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `011111` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `901` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**File:** `TD-TC-001111.step2.reversal.json`, status `pending_sme`<br><br>**Step 4:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 5:** **Segment 100 (Standard Message), Length `089`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5182320509357431`; **Card Discretionary Block Data** = `270610151089938` ❌; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `000002` ; **Approval Number** = `PA33HG` ⚠️ (run-time link to step 1); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 6:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `901` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 7: What is wrong.** Step 2 Card Discretionary Block Data = `270610151089938` - the full track of step 1 (`270610151089938`). A follow-up sends truncated Track 2 = YYMM only (p.81, p.94). ❌<br><br>**Step 8: Corrected version.** Card Discretionary Block Data `2706` ❌→✅; Segment 100 length `089` → `078` ❌→✅.

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**126 TCs / 144 follow-on files**<br>TC-001162 to TC-001165 (4 TCs)<br>TC-001168 to TC-001170 (3 TCs)<br>TC-001172 to TC-001175 (4 TCs)<br>TC-001185 to TC-001188 (4 TCs)<br>TC-001191 to TC-001193 (3 TCs)<br>TC-001195 to TC-001198 (4 TCs)<br>TC-001205<br>TC-001209 to TC-001212 (4 TCs)<br>TC-001218 to TC-001225 (8 TCs)<br>TC-001255 to TC-001264 (10 TCs)<br>… 14 more ranges (full TC list available on request)<br>Entry modes: `CREDENTIAL_ON_FILE` (50), `MANUAL` (48), `EMV_FALLBACK` (28)

</td>
<td align="left" valign="top">

**Test data defect**<br>(follow-on expiry sent as MMYY, not YYMM)

</td>
<td align="left" valign="top">

**After a keyed, credential-on-file or fallback-to-manual original, the follow-on step copies the original's MMYY expiry instead of sending it in the YYMM storage format.**<br><br>**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"* - this is the original request.<br>**§10.1.8.2** (p.94): *"The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."* and **§10.1.1.2** (p.81): *"All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."*<br><br>Read as YYMM, most of these values give a month above 12 (e.g. `0330` = month 30).<br><br>**Fix:** in the follow-on step send the expiry as YYMM (MMYY `0330` → YYMM `3003`).

</td>
<td align="left" valign="top">

**Test case:** **TC-001162** (BR1_TS5_TC4)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br><br>**Goal:** keyed purchase, then its Purchase Reversal.<br><br>**File:** `TD-TC-001162.step1.purchase.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `072`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5115148668088592`; **Card Discretionary Block Data** = `0330` ✅ (MMYY, keyed); **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `011621` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `011` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**File:** `TD-TC-001162.step2.reversal.json`, status `pending_sme`<br><br>**Step 4:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 5:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5115148668088592`; **Card Discretionary Block Data** = `0330` ❌; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `000002` ; **Approval Number** = `7IYI8R` ⚠️ (run-time link to step 1); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 6:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `011` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 7: What is wrong.** Step 2 sends `0330`, the MMYY of step 1; a follow-up sends YYMM. ❌<br><br>**Step 8: Corrected version.** Card Discretionary Block Data `3003` ❌→✅.

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**10 TCs**<br>TC-001294<br>TC-001312<br>TC-001328<br>TC-001343<br>TC-001358<br>TC-001373<br>TC-001388<br>TC-001403<br>TC-001416<br>TC-001445

</td>
<td align="left" valign="top">

**Test data defect**<br>(completed authorization missing from the totals)

</td>
<td align="left" valign="top">

**After an Authorization Only and its completion, the Totals Request counts the completion but with amount `00000000` and Grand Total `00000000`.**<br><br>**Appendix G** (p.545): *"0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"* - the completion is a Purchase/Capture.<br>**§9.2** (p.72): *"A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total."*<br><br>Checked by hand for every Totals flow of the run (purchase, purchase + reversal, Mail/Phone purchase ± reversal, authorization ± cancellation are correct, including the `AO` bucket). Only the completion flows are wrong.<br><br>**Fix:** `CC` bucket count `00001`, amount `00001500`, Grand Total `00001500` for a $15.00 completion.

</td>
<td align="left" valign="top">

**Test case:** **TC-001294** (BR1_TS11_TC15)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br><br>**Goal:** authorization $15.00, completion $15.00, then the Totals Request.<br><br>**File:** `TD-TC-001294.step3.totals.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105). ✅<br><br>**Step 2:** **Segment 105 (Totals), Length `101`.** **Prompt Code** = `990` ✅; **Totals Date** = `111111` ✅; **Hardware / Software / Firmware Version** = `MZ3AAYCX` / `QQND0U7W` / `TTHXJWLT` ⚠️; **Sequence Number** = `012942`; **Currency Code** = `840`; **Grand Total** = `00000000` ❌; **Card Label** = `CC  ` ✅; **Card Type Total Count** = `00001` ✅; **Card Type Total Amount** = `00000000` ❌.<br><br>**Step 3: What is wrong.** The completed $15.00 is counted (`00001`) but not added: amount `00000000`, Grand Total `00000000`. ❌<br><br>**Step 4: Corrected version.** Card Type Total Amount `00001500`, Grand Total `00001500` ❌→✅; segment length unchanged.

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**100 TCs**<br>• 96 Sequence Number / Terminal Identifier negatives:<br>TC-001064 to TC-001067 (4 TCs)<br>TC-001088 to TC-001091 (4 TCs)<br>TC-001111 to TC-001114 (4 TCs)<br>TC-001139 to TC-001142 (4 TCs)<br>TC-001162 to TC-001165 (4 TCs)<br>TC-001185 to TC-001188 (4 TCs)<br>… 22 more ranges (full TC list available on request)<br>• field-level negatives: TC-001658, TC-001659<br>• Mail/Phone entry-mode negatives without Segment 130: TC-001430, TC-001431

</td>
<td align="left" valign="top">

**Test design defect**<br>(negative test breaks more than one rule)

</td>
<td align="left" valign="top">

**Negative TCs that should break exactly one rule break two or more**, so a decline may come from the extra fault.<br><br>• 96 negatives change only the Sequence Number or Terminal Identifier of the follow-on step, but also carry: full track in the follow-on (S.No 3) in 50; MMYY expiry in the follow-on (S.No 4) in 46; EMV Segment 130 (S.No 1-2) in 20.<br>• TC-001658, TC-001659: the targeted Segment 111 field is wrong as intended, and the EMV Segment 130 data is invalid too (S.No 1-2).<br>• TC-001430, TC-001431 send chip entry modes `05` / `07` in a Mail/Phone Authorization Only without Segment 130 (**§12.20** p.270: *"It always appears in Data Section No. 3 of an EMV Financial Transaction Request."*).<br><br>**Fix:** build each negative from a valid message and change only the target field.

</td>
<td align="left" valign="top">

**Test case:** **TC-001064** (BR1_TS1_TC5)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br><br>**Goal:** change only the Sequence Number / Terminal Identifier of the follow-on step.<br><br>**File:** `TD-TC-001064.step1.purchase.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5132435997373244`; **Card Discretionary Block Data** = `310320106977430` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `010641` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `243615932914280852936632…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `TP78KVIWAAM6BV2NQVBYYLZI…` (984 characters) ❌ (S.No 1)<br><br>**File:** `TD-TC-001064.step2.reversal.json`, status `pending_sme`<br><br>**Step 5:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 6:** **Segment 100 (Standard Message), Length `089`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5132435997373244`; **Card Discretionary Block Data** = `310320106977430` ❌ (S.No 3); **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `000002` (target); **Approval Number** = `DZ6CR0` ⚠️ (run-time link); **Terminal Identifier** = `JX41894821001` (target); **Partial Approval Indicator** = `1` ✅.<br><br>**Step 7:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 8: What is wrong.** The intended change is there, but the follow-on also carries the full track (S.No 3) and step 1 the invalid Segment 130 data (S.No 1-2). ❌<br><br>**Step 9: Corrected version.** Valid step 1, YYMM in step 2; keep only the target change. ❌→✅

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**82 TCs** (48 'already closed' + 30 issuer-decline + 4 decision-table)<br>• 15 × Time-out Reversal x2 (after the original is closed)<br>• 15 × Cancellation x2 (after the original is closed)<br>• 8 × Purchase Reversal x2 (after the original is closed)<br>• 8 × Purchase/Capture (card issuer declines)<br>• 8 × Void of a Merchandise Return x2 (after the original is closed)<br>• 8 × Merchandise Return (card issuer declines)<br>• 8 × Balance Inquiry (card issuer declines)<br>• 4 × Mail/Phone Purchase (card issuer declines)<br>• 2 × Mail/Phone Reversal x2 (after the original is closed)<br>• 2 × Mail/Phone Authorization Only (card issuer declines)<br>• 1 × decision-table test (final-amount transaction with the table sent)<br>• 1 × decision-table test (card-present transaction with the table sent)<br>• 1 × decision-table test (terminal state code 00 without the table)<br>• 1 × decision-table test (both mutually exclusive sub-tables sent)<br>Source: `conformance_audit\defect_register.csv` (`CONF_G7_NEGATIVE_UNLABELLED`)

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(negative names no violated rule)

</td>
<td align="left" valign="top">

**82 negative TCs expect a decline or an issuer decision but do not say which spec rule makes the request fail.**<br><br>The run's own conformance audit reports them as *business-level negative … names no violated rule*; `violated_element_name` is empty.<br><br>**'Already closed' (48):** expected `1` at tier `FLAG`, name ends *(to confirm)*. ATL105 states this only for a TOR, **§2.3.1** (p.40): *"BUYPASS declines a TOR request as an unmatched reversal when BUYPASS has not received the original financial transaction request related to the TOR; or when the original financial transaction has already been reversed."* No such sentence exists for a second Purchase Reversal, Cancellation, Void of a Merchandise Return or Mail/Phone Reversal.<br><br>**Issuer declines (30):** the request is a normal valid message; nothing in it makes the host decline.<br><br>**Decision-table (4):** expected outcome `issuer_decides` or *declined (to confirm)* with no rule named.<br><br>**Fix:** TOR x2 → cite §2.3.1; otherwise name the violated rule, or remove the decline expectation.

</td>
<td align="left" valign="top">

**Test case:** **TC-001075** (BR1_TS1_TC15)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm)"*<br><br>**Goal:** reverse an approved purchase, then send the same reversal again.<br><br>**File:** `TD-TC-001075.step2.reversal.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `089`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5158551592631387`; **Card Discretionary Block Data** = `271220113374827` ❌ (S.No 3/4); **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `010751` ; **Approval Number** = `LHFM2E` ⚠️ (run-time link to step 1); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**File:** `TD-TC-001075.step3.reversal.json`, status `pending_sme`<br><br>**Step 4:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 5:** **Segment 100 (Standard Message), Length `089`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5158551592631387`; **Card Discretionary Block Data** = `271220113374827` ❌ (S.No 3/4); **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `010751` ; **Approval Number** = `BRSUBM` ⚠️ (run-time link to step 1); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 6:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 7: What is wrong.** Steps 2 and 3 are the same reversal; at run time step 3 repeats step 2. The TC names no rule for the expected decline. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**6 TCs**<br>TC-001430 → entry mode `05`<br>TC-001431 → entry mode `07`<br>TC-001432 → entry mode `02`<br>TC-001433 → entry mode `91`<br>TC-001434 → entry mode `79`<br>TC-001435 → entry mode `82`

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(negative with no spec basis)

</td>
<td align="left" valign="top">

**Mail/Phone Authorization Only sent with a card-present entry mode is expected to be declined, but no ATL105 sentence says so.**<br><br>The TCs cite only §10.1.1 (p.81, *Manual entry is allowed on a credit card transaction*) and p.83 (supported credit transactions); the expected `1` is tier `FLAG`, name ends *(to confirm)*. Appendix J (p.638-639) lists these codes as valid PAN entry modes; no sentence restricting them on Mail/Phone transactions was found in the 2026-4 text.<br><br>**Fix:** cite the rule that forbids these entry modes on Mail/Phone transactions, or remove the decline expectation.

</td>
<td align="left" valign="top">

**Test case:** **TC-001432** (BR1_TS19_TC26)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm)"*<br><br>**Goal:** Mail/Phone Authorization Only with entry mode 02 (swipe).<br><br>**File:** `TD-TC-001432.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `B` + `020` (Mail/Phone Authorization Only, Credit) ✅; **Account Number** = `5172675192990935`; **Card Discretionary Block Data** = `320210195102940` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `014321` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `021` (Length `003`) (intended)<br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 4: What is wrong.** The message is well formed; the expected decline has no stated spec basis. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**585 TCs**<br>Terminal Identifiers: `JX41894821001` (809 files), `VZ15598162001` (113 files), `JX41894821002` (48 files), `BM11912622001` (21 files), `KC47645707001` (21 files), `QU36070249001` (14 files), `JX00894821001` (2 files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(placeholder terminal)

</td>
<td align="left" valign="top">

**Every request uses a generated Terminal Identifier, not one set up at BUYPASS.**<br><br>**Element 102** (p.417): *"The Terminal Identifier must be assigned by and set up at BUYPASS."*<br><br>`awaiting_inputs`: *Terminal Identifier of merchant &lt;Mxx&gt; registered with the host (merchants.json terminal_id); &lt;value&gt; is a same-layout generated value*; `merchant_provenance` = `placeholder`.<br><br>**Action:** client supplies the registered terminals.

</td>
<td align="left" valign="top">

**Test case:** **TC-001061** (BR1_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** basic chip purchase (Segment 100 only).<br><br>**Step 1: Segment 100.** **Terminal Identifier** = `JX41894821001` ⚠️; **Segment Length** = `083` ✅ (17 fields + 17 Field Separators).<br><br>**Step 2: Conclusion.** Waiting for the client value.

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**115 TCs**<br>• Segment 102: 35 TCs<br>• Segment 104: 35 TCs<br>• Segment 104: 80 TCs<br>• Segment 108: 115 TCs<br>• Segment 114: 115 TCs<br>• Segment 153: 115 TCs

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(merchant capabilities)

</td>
<td align="left" valign="top">

**Optional segments are left out because the merchant's capabilities are not known.**<br><br>• Segment 102: *Is the merchant a fuel merchant?*<br>• Segment 104: *Does the merchant capture purchase-card data?*<br>• Segment 104: *Purchase-card*<br>• Segment 108: *Does the merchant run loyalty with the payment?*<br>• Segment 114: *Does the merchant send SKU data?*<br>• Segment 153: *Is the merchant entitled to First Data provisioned Network Tokens?*<br><br>**Action:** client answers the capability questions (`merchants.json` → `capabilities`); regenerate.

</td>
<td align="left" valign="top">

**Test case:** **TC-001541** (BR1_TS47_TC1)<br><br>**Step 1:** `awaiting_inputs` lists the pending segments. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**74 TCs** (every Totals Request)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(device versions)

</td>
<td align="left" valign="top">

**Hardware, Software and Firmware Version in the Totals Request are random strings.**<br><br>**§12.6** (p.236): Hardware Version *"Identifies the device’s hardware level version number."* These are device values.<br><br>**Action:** use the versions of the certified device that runs the test.

</td>
<td align="left" valign="top">

**Test case:** **TC-001078** (BR1_TS1_TC18)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br><br>**Goal:** Totals Request at the end of the flow.<br><br>**File:** `TD-TC-001078.step3.totals.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105). ✅<br><br>**Step 2:** **Segment 105 (Totals), Length `084`.** **Prompt Code** = `990` ✅; **Totals Date** = `111111` ✅; **Hardware / Software / Firmware Version** = `3W92CYI0` / `PWPVVWSL` / `BF8NGGH9` ⚠️; **Sequence Number** = `010782`; **Currency Code** = `840`; **Grand Total** = `00000000` ; **Card Label** = `None` ; **Card Type Total Count** = `None` ; **Card Type Total Amount** = `None` .<br><br>**Step 3: Conclusion.** Versions awaited from the client. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**All 585 TCs**<br>• 564 × `pending_sme`<br>• 21 × `blocked_verification`:<br>TC-001073 to TC-001074 (2 TCs)<br>TC-001096 to TC-001097 (2 TCs)<br>TC-001123 to TC-001124 (2 TCs)<br>TC-001147 to TC-001148 (2 TCs)<br>TC-001170 to TC-001171 (2 TCs)<br>TC-001193 to TC-001194 (2 TCs)<br>TC-001220 to TC-001221 (2 TCs)<br>TC-001242 to TC-001243 (2 TCs)<br>… 5 more ranges (full TC list available on request)

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**No TC of the run is executable yet.**<br><br>• 564 TCs are `pending_sme` (fact tickets: `FACT_RESOLUTION_CONFIG_MISSING`/program_requirements 585, `FACT_RESOLUTION_CONFIG_MISSING`/emv_profile 145, `ISSUER_OUTCOME_PROFILE_MISSING`/issuer_outcome_profile 65).<br>• 21 TCs failed the generator's own verification (`REJECTED_FINAL`): *RULE_CHECK_UNEVALUABLE: LEG-NONFUEL-AMOUNT-MAX-LENGTH (value_length_max) could not be read from the composed message*.<br><br>**Action:** close the SME tickets and client inputs, re-run the generator, re-verify the rejected flows.

</td>
<td align="left" valign="top">

**Test case:** **TC-001073** (BR1_TS1_TC13)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br><br>**Goal:** the first rejected flow.<br><br>**File:** `TD-TC-001073.step1.purchase.json`, status `blocked_verification`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5159723897430984`; **Card Discretionary Block Data** = `290620118694557` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `010731` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `143569369311823384472415…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `R4TMUL6KFUVUX4ALID3IEOII…` (984 characters) ❌ (S.No 1)<br><br>**Step 5: Why it is blocked.** `REJECTED_FINAL`: *RULE_CHECK_UNEVALUABLE: LEG-NONFUEL-AMOUNT-MAX-LENGTH (value_length_max) could not be read from the composed message*. ⚠️

</td>
</tr>
</tbody>
</table>

### BROP - Terminal & Host Operations (shared part) (S.No 13-16)

Folder `New 11\mastercard_credit\terminal_and_host_operations` · 128 TCs (43 host, 85 device) · 45 test-data files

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

13

</td>
<td align="left" valign="top">

**1 TC**<br>TC-004059

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV Segment 130 (same as S.No 1-2))

</td>
<td align="left" valign="top">

**The financial step of the download flow carries the same EMV faults as S.No 1-2** (random EMV Additional Information; EMV Chip Data without TLV/AID; EMV Card Sequence Number `025`; Segment 130 length).<br><br>**Fix:** as S.No 1-2.

</td>
<td align="left" valign="top">

**Test case:** **TC-004059** (BROP_TS9_TC7)<br><br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load"*<br><br>**Goal:** a purchase whose response requests a download.<br><br>**File:** `TD-TC-004059.step1.purchase.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5187985460413202`; **Card Discretionary Block Data** = `291020157827975` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `040591` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `848056466774338313766549…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `R6F37LX1XZZOR7ROG9C34XKY…` (984 characters) ❌ (S.No 1)<br><br>**Step 5: Conclusion.** Same fix as S.No 1-2. ❌

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**15 TCs**<br>TC-004024 = TC-004021<br>TC-004025 = TC-004018<br>TC-004026 = TC-004017<br>TC-004029 = TC-004028<br>TC-004034 = TC-004030<br>TC-004035 = TC-004031<br>TC-004036 = TC-004032<br>TC-004037 = TC-004033<br>TC-004043 = TC-004038<br>TC-004044 = TC-004039<br>TC-004045 = TC-004040<br>TC-004046 = TC-004041<br>TC-004047 = TC-004042<br>TC-004049 = TC-004048<br>TC-004051 = TC-004050

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(negative identical to its positive)

</td>
<td align="left" valign="top">

**15 negative TCs send exactly the same request as a positive TC** (only the Sequence Number differs), so the message itself cannot cause the expected decline.<br><br>• 'declined' variants of Totals, Totals with Proprietary Data Load, Electronic Mail, Proprietary Data Load, TransArmor Key Load and CA Public Key File Load: expected `1` at tier `FLAG`, no violated element, no stated host condition.<br>• TC-004024 *Totals for a date before the third most recent date with activity* sends Totals Date `111111`. **Element 105** (p.419): *"Totals cannot be requested for a date prior to the third most recent date with activity."* and *"111111 111111 Identifies a request for totals for the period of time since the last 999999 code was used."* - the old date is never sent.<br>• TC-004025 *password that does not match the merchant profile* sends an empty Password (Element 65), identical to TC-004018.<br><br>**Fix:** put the tested condition into the request (an MMDDYY date older than the third most recent date with activity; a wrong Password), or state the host-side setup that causes the decline.

</td>
<td align="left" valign="top">

**Test case:** **TC-004024** (BROP_TS2_TC8)<br><br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a date before the third most recent date with activity → declined"*<br><br>**Goal:** request totals for a date older than allowed (expected decline).<br><br>**File:** `TD-TC-004024.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105). ✅<br><br>**Step 2:** **Segment 105 (Totals), Length `084`.** **Prompt Code** = `990` ✅; **Totals Date** = `111111` ✅; **Hardware / Software / Firmware Version** = `FQ4R0WSY` / `A1R7QXCZ` / `6KZUA8XA` ⚠️; **Sequence Number** = `040241`; **Currency Code** = `840`; **Grand Total** = `00000000` ; **Card Label** = `None` ; **Card Type Total Count** = `None` ; **Card Type Total Amount** = `None` .<br><br>**Step 3: What is wrong.** The request is identical to TC-004021; `111111` asks for totals since the last clear, not an old date. ❌<br><br>**Step 4: Corrected version.** Totals Date = an MMDDYY settlement date before the third most recent date with activity. ❌→✅

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**42 TCs** (every host TC with test data)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(placeholder terminal and device versions)

</td>
<td align="left" valign="top">

**Every request uses a generated Terminal Identifier, and Hardware / Software / Firmware Versions are random strings.**<br><br>**Element 102** (p.417): *"The Terminal Identifier must be assigned by and set up at BUYPASS."* The TransArmor (`++`) and CA Public Key (`+*`) Device Types are correct (p.417).<br><br>**Action:** client supplies the registered terminal and the certified device versions.

</td>
<td align="left" valign="top">

**Test case:** **TC-004017** (BROP_TS2_TC1)<br><br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for the current settlement date and end of day"*<br><br>**Goal:** Totals for the current settlement date and end of day.<br><br>**File:** `TD-TC-004017.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105). ✅<br><br>**Step 2:** **Segment 105 (Totals), Length `084`.** **Prompt Code** = `990` ✅; **Totals Date** = `222222` ✅; **Hardware / Software / Firmware Version** = `FQ4R0WSY` / `A1R7QXCZ` / `6KZUA8XA` ⚠️; **Sequence Number** = `040171`; **Currency Code** = `840`; **Grand Total** = `00000000` ; **Card Label** = `None` ; **Card Type Total Count** = `None` ; **Card Type Total Amount** = `None` .<br><br>**Step 3: Conclusion.** Waiting for client values. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**All 128 TCs**<br>• 80 × `requires_review`<br>• 40 × `pending_sme`<br>• 5 × `ready`<br>• 2 × `blocked_verification`<br>• 1 × `blocked_no_test_data`

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 5 TCs are `ready`.**<br><br>• 85 device checkpoints have no request (*Verify on the device: …*); they are checked on the terminal, not against BUYPASS.<br>• TC-004023 `blocked_verification`: *PARAMETER_NOT_PLACED: composer's own completeness check found the scenario's own parameter never landed in the composed message — SCENARIO_PARAMETER_NOT_PLACED: 'Nonfuel Amount' (element 58) has no field in any leg of th*<br>• TC-004027 `blocked_verification`: *PARAMETER_NOT_PLACED: composer's own completeness check found the scenario's own parameter never landed in the composed message — SCENARIO_PARAMETER_NOT_PLACED: 'Nonfuel Amount' (element 58) has no field in any leg of th*<br>• TC-004052 `blocked_no_test_data`: *no test data file*<br><br>**Action:** review the device checkpoints, add the Communications Test request, re-verify the rejected flows.

</td>
<td align="left" valign="top">

**Example:** **TC-004023** (BROP_TS2_TC7) `blocked_verification`; **TC-004027** (BROP_TS2_TC11) `blocked_verification`; **TC-004052** (BROP_TS8_TC1) `blocked_no_test_data`. ⚠️

</td>
</tr>
</tbody>
</table>
