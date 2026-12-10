# MasterCard Credit Partial Run ATL105 (08-12-2026): Defect Summary (ATL105 2026-4)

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

`C:\Users\F5H46GZ\OneDrive - Fiserv Corp\Documents\8_12_2026_partial_run\mastercard_credit` (partial run; the folder also holds 10 other network folders, not covered here)

</td>
</tr>
<tr>
<td align="left" valign="top">

BRs summarised

</td>
<td align="left" valign="top">

**1 network BR: BR3 MasterCard Credit** (requirement `BR-12B94100`; TC display ids in this run start `BR1_…`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases

</td>
<td align="left" valign="top">

`mastercard_credit\test_cases\test_cases.jsonl` - **599 TCs** (578 `pending_sme`, 21 `blocked_verification`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

`mastercard_credit\test_data` - **1,033 files**; every TC reference resolves (1,033 legs opened). The TC inline request equals the file for Prompt Code / Account Number / Nonfuel Amount / Sequence / Approval Number in every leg, except Account Number in 65 issuer-outcome TCs (inline empty: test card awaited)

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

No comparison with any earlier run. The ATL105 compendium, the knowledge base and the earlier `md_files` sheets were **not** used as a source; every quote below was checked against the text of its 2026-4 PDF page

</td>
</tr>
<tr>
<td align="left" valign="top">

Framework knowledge applied

</td>
<td align="left" valign="top">

`regression-artifact-validator` trained test-data rules (`validate-td-against-atl105-spec.py`) run on every TC; each finding used here was re-checked against the 2026-4 text. Validator false positive not used: State Code `00` in TC-001281/-282 (deliberate, p.583)

</td>
</tr>
<tr>
<td align="left" valign="top">

Build

</td>
<td align="left" valign="top">

`mastercard_credit-7fc16a2dc9`, run_id `20261208T091227898337Z`, spec_version in the run `2026-5`, state `CANDIDATE`

</td>
</tr>
<tr>
<td align="left" valign="top">

Evidence

</td>
<td align="left" valign="top">

`MasterCard_Credit_ATL105_08_12_2026_Evidence\` - `defect_register.csv` (every TC of every row, with S.No), `evidence.json`, `validator_findings.json` and the scripts

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 102** Product Code, **Segment 105** Totals, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The **Prompt Code** in Segment 100 = 1-character Transaction Type (Appendix G) + 3-character Card Type (Appendix E; `020` = Credit, p.521). A multi-step flow has one file per step (`TD-TC-<id>.step<n>.<role>.json`). Signs: ❌ = defect in this field, ⚠️ = open item (client value or SME decision), ✅ = checked and correct, ❌→✅ = corrected value.

**Program scope:** every rule is applied only to MasterCard credit. Values the run declares as stand-ins (`test_data_meta\<file>.meta.json` → `valueSubstitutions`: `runtime_link` or `awaiting_client_value`) are open items, not defects, unless they break the element's own layout or a value ATL105 itself fixes.

**What the row groups mean** (rows are ordered by these groups):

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

the TC is built, scoped or labelled wrongly (wrong expected result, negative with no or several violations, wrong spec basis)

</td>
<td align="left" valign="top">

Generator team fixes the TC

</td>
</tr>
<tr>
<td align="left" valign="top">

**Coverage gap**

</td>
<td align="left" valign="top">

spec scenarios, values or rules that are not tested

</td>
<td align="left" valign="top">

Generator team adds TCs, or SME records an exclusion

</td>
</tr>
<tr>
<td align="left" valign="top">

**Open item**

</td>
<td align="left" valign="top">

cannot be decided from the spec alone, spec conflict, or waiting for client values

</td>
<td align="left" valign="top">

SME / BUYPASS / client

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

*Validator (framework) false positives* are not a group here; the one found (State Code `00`) is noted in the header.

## Summary

- **1 BR (BR3 MasterCard Credit)**, **599 TCs**, **1,033 test-data files** (1,033 legs checked).
- **22 defect rows** (S.No 1-22): **4** test data defects, **3** test design / labelling defects, **4** coverage gaps, **10** open items, **1** execution-readiness row.
- Wire format of Segments 100 and 111 is sound: Segment Length, Number of Segments and table lengths add up in every file; the only length faults outside Segment 130 are inside deliberate negatives.
- Checked and correct: Prompt Code Card Type `020` everywhere; Partial Approval Indicator `1` on all transactions (Element 121 p.440: *Required on all transactions*); magnetic-stripe follow-ons use entry mode `02` after an original `90` (41 files; Appendix J footnote 1, p.638); Segment 102 Quantity × Unit Price = Product Amount in 126 of 126 files; Totals Date `111111` (Element 105 p.419); Sequence Number negatives match Element 86 (p.409).
- The main problems are **EMV Segment 130 content** (random Additional Information and non-TLV chip data in every EMV request), **Totals Requests** (random Card Label, counts that do not follow §9.2), **negatives** (extra violations or no stated rule), **coverage** (68 deferred scenarios, entry modes 80/86/95, no per-rule tests) and **no TC being executable** (missing `fact_resolution.json` and client inputs).

### Key findings across the run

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

**144 TCs / 148 TD files** - every file with Segment 130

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

**143 TCs / 147 TD files**

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

Every Totals Request sends a random 4-digit Card Label instead of the MasterCard label `CC`.

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

**74 TCs / 74 Totals Request files** (every Totals Request of the run)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

The counts and amounts in the Totals Request do not add up from the transactions sent earlier in the same flow.

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

**62 TCs** (of 74 with a Totals Request)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

Negative TCs that should break exactly one rule break two or more

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

**26 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

74 negative TCs expect a decline (Response Code `1`) but do not say which spec rule makes the request fail.

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

**74 TCs** (48 'already closed' + 26 issuer-decline)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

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

8

</td>
<td align="left" valign="top">

68 of 170 planned scenarios (40%) produced no test cases.

</td>
<td align="left" valign="top">

Coverage gap

</td>
<td align="left" valign="top">

**68 scenarios with no TCs** (no TD files exist)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

Appendix J entry modes 80, 86, 95 are never tested.

</td>
<td align="left" valign="top">

Coverage gap

</td>
<td align="left" valign="top">

**Entry modes never used by a positive TC:** `80`, `86`, `95`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

29 planned tests were dropped because the generator could not decide where a spec rule applies

</td>
<td align="left" valign="top">

Coverage gap

</td>
<td align="left" valign="top">

**29 planned TCs not generated**

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

None of the 324 request rules linked to this BR has a test case of its own

</td>
<td align="left" valign="top">

Coverage gap

</td>
<td align="left" valign="top">

**324 request rules**, 0 tested by their own TC

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

Terminal Identifier negatives on non-TOR follow-ons rest on a rule ATL105 states only for TORs.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**38 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

A Mail/Phone Authorization Only (`B`) is completed with Transaction Type `6` (Mail/Phone Purchase).

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**10 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

Stored-credential (entry mode `10`) requests send the expiry as MMYY; ATL105 also says stored card data is sent as YYMM.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**84 TCs** (every entry mode `10` TC)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

The completion of an EMV Authorization Only is sent as a plain Financial Transaction Request without Segment 130.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**20 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

The expected answer is a set of codes (for example *any of 0, 2*) instead of the one code BUYPASS returns.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**222 TCs** accept more than one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

The generator could not decide whether Segment 123 is sent.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**69 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

Every request uses a generated Terminal Identifier, not one set up at BUYPASS.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**599 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

Optional segments are left out because the merchant's capabilities are not known.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**111 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

The expected outcome depends on a test card that is not supplied.

</td>
<td align="left" valign="top">

Open item

</td>
<td align="left" valign="top">

**76 TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

21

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

22

</td>
<td align="left" valign="top">

No TC of the run is executable yet.

</td>
<td align="left" valign="top">

Execution readiness blocker

</td>
<td align="left" valign="top">

**All 599 TCs**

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
<th align="left" valign="top">Coverage</th>
<th align="left" valign="top">Open items</th>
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

599

</td>
<td align="left" valign="top">

1,033

</td>
<td align="left" valign="top">

1-22

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

22

</td>
</tr>
</tbody>
</table>

## Defect table

Column 2 lists the TCs (ranges for long lists - every TC is in `defect_register.csv`). Column 5 walks through one real test-data file.

### BR3 - MasterCard Credit (S.No 1-22)

Folder `8_12_2026_partial_run\mastercard_credit` · 599 TCs · 1,033 test-data files · build `mastercard_credit-7fc16a2dc9`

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

**144 TCs / 148 TD files** - every file with Segment 130<br>TC-001211<br>TC-001213 to TC-001220 (8 TCs)<br>TC-001222 to TC-001232 (11 TCs)<br>TC-001234 to TC-001236 (3 TCs)<br>TC-001238 to TC-001240 (3 TCs)<br>TC-001242 to TC-001249 (8 TCs)<br>TC-001251 to TC-001261 (11 TCs)<br>TC-001263 to TC-001265 (3 TCs)<br>TC-001267 to TC-001268 (2 TCs)<br>TC-001468 to TC-001480 (13 TCs)<br>… 21 more ranges (every TC is in `defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its `step1` file)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV Additional Information not in Appendix T layout)

</td>
<td align="left" valign="top">

**Every EMV chip request sends 984 random characters as EMV Additional Information instead of the EMV Table Data value `EMVYES` / `EMVNOT`.**<br><br>**Element 118 EMV Additional Information** (p.439): *"When EMV Additional Information Indicator has a value of 001, EMV table data is included here."*<br><br>**Appendix T EMV Table Data** (p.701): Table ID `001`, *Len.: 6*; *"EMVYES This code indicates that the device is able to receive EMV Table Data."* *"EMVNOT This code indicates that the device is unable to receive EMV Table Data."*<br><br>In all 148 files: Indicator `001`, Length `984`, data = 984 random upper-case letters and digits. The sidecar (`test_data_meta\<file>.meta.json`) gives this field `dataSource: platform_default` and does **not** list it in `valueSubstitutions`: it is not a declared stand-in. The Segment 130 Segment Length is calculated with the 984 characters.<br><br>**Fix:** send Indicator `001`, Length `006`, Information `EMVYES` and recalculate the Segment 130 length.

</td>
<td align="left" valign="top">

**Test case:** **TC-001211** (BR1_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** the basic EMV contact chip purchase, approved.<br><br>**File:** `TD-TC-001211.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5193551182961217`; **Card Discretionary Block Data** = `300620102903748` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012111` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `087110981577386682953891…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `XPXZRQBX814S3CAQ0ZNJ63H6…` (984 characters) ❌ (S.No 1)<br><br>**Step 5: What is wrong.** **EMV Additional Information** = 984 random characters, Length `984`; for Indicator `001` Appendix T allows only `EMVYES` / `EMVNOT` (6 characters).<br><br>**Step 6: Corrected version.** Indicator `001` ✅, Length `006` ❌→✅, Information `EMVYES` ❌→✅; Segment 130 length recalculated ❌→✅.

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**143 TCs / 147 TD files**<br>TC-001211<br>TC-001213 to TC-001220 (8 TCs)<br>TC-001222 to TC-001232 (11 TCs)<br>TC-001234 to TC-001236 (3 TCs)<br>TC-001238 to TC-001240 (3 TCs)<br>TC-001242 to TC-001249 (8 TCs)<br>TC-001251 to TC-001261 (11 TCs)<br>TC-001263 to TC-001265 (3 TCs)<br>TC-001267 to TC-001268 (2 TCs)<br>TC-001468 to TC-001480 (13 TCs)<br>… 21 more ranges (every TC is in `defect_register.csv`)<br>Knock-on in the same files: EMV Chip Data Length, EMV Card Sequence Number (`140` TCs), Segment 130 length

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV Chip Data stand-in is not TLV chip data)

</td>
<td align="left" valign="top">

**EMV Chip Data is 999 random decimal digits: no Tag/Length/Value items, no AID.** The run declares it an awaiting client value (`valueSubstitutions` → `awaiting_client_value`, reason *fact_resolution.json is missing or invalid*), but the delivery contract (`DELIVERY_CONTRACT.md`) requires a stand-in *of the element's own layout*, and this one is not.<br><br>**Element 190 EMV Chip Data** (p.478): *"All fields after the table length are in binary format."* *"Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)."*<br>**Appendix R** (p.697) shows the layout: a BCD length, then TLVs such as `9F06` AID, `9F02` amount, `9F26` cryptogram.<br><br>**Element 188 EMV Card Sequence Number** (p.477): *"Three spaces if EMV Tag 5F34 is not provided by the EMV chip card"*. The files send `025` although the chip data has no Tag 5F34.<br><br>Because the chip data is not TLV, **EMV Chip Data Length** `999` and the **Segment 130 length** cannot be right either; the contactless requests carry no contactless-specific tags (validator note `EMV_CONTACTLESS_TEMPLATE`).<br><br>**Fix:** use a format-valid TLV stand-in (BCD length + TLVs incl. `9F06`, no `5A`/`57`), make Element 188 match Tag 5F34, recalculate Element 189 and the Segment 130 length; replace with real kernel data when the client supplies it.

</td>
<td align="left" valign="top">

**Test case:** **TC-001240** (BR1_TS2_TC1)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved"*<br><br>**Goal:** a basic EMV contactless purchase.<br><br>**File:** `TD-TC-001240.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5185233337908936`; **Card Discretionary Block Data** = `301020119394871` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012401` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `071` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `486204849351735235227275…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `EAMHC50ODTH426QT444W3CJR…` (984 characters) ❌ (S.No 1)<br><br>**Step 5: What is wrong.** **EMV Chip Data** has no TLV structure and no Tag `9F06`/`84` (Element 190, p.478); **EMV Card Sequence Number** `025` with no Tag 5F34 in the data (Element 188, p.477); Element 189 and the Segment 130 length are calculated from the invalid data. ❌<br><br>**Step 6: Corrected version.** A TLV stand-in (example: `9F06` `A0000000041010`, `9F02`, `9F26`, `82`, `9F36`, `9F37`, `95`, `9C`, `9F10`) with Element 189 = its byte length, Element 188 = Tag 5F34 or three spaces, Segment 130 length recalculated. ❌→✅

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**74 TCs / 74 Totals Request files** (every Totals Request of the run)<br>TC-001229 to TC-001230 (2 TCs)<br>TC-001258 to TC-001259 (2 TCs)<br>TC-001290 to TC-001291 (2 TCs)<br>TC-001318 to TC-001319 (2 TCs)<br>TC-001345 to TC-001346 (2 TCs)<br>TC-001372 to TC-001373 (2 TCs)<br>TC-001404 to TC-001405 (2 TCs)<br>TC-001431 to TC-001432 (2 TCs)<br>TC-001450 to TC-001451 (2 TCs)<br>TC-001464 to TC-001465 (2 TCs)<br>… 26 more ranges (every TC is in `defect_register.csv`)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Card Label is not `CC`)

</td>
<td align="left" valign="top">

**Every Totals Request sends a random 4-digit Card Label instead of the MasterCard label `CC`.**<br><br>**Element 13 Card Label** (p.372): *"Representation: Fixed length of four alphanumeric characters; left-aligned and space-filled"*; *"MasterCard®/ Visa® CC"*.<br>**§9.2 Local Totals** (p.71): *"CC MasterCard®, Visa®"*.<br><br>Values sent: `7740`, `5063`, `6947`, `1859`, `2318`, `0925` … (74 different values). The sidecar lists Card Label, Card Type Total Count / Amount and Grand Total as `awaiting_client_value` with the reason *CARD_LABEL_MISSING: … fact_resolution.json is missing or invalid*. The label is not a client value: ATL105 fixes it as `CC`.<br><br>**Fix:** Card Label `CC  ` (left-aligned, space-filled) and recalculate the Segment 105 length.

</td>
<td align="left" valign="top">

**Test case:** **TC-001229** (BR1_TS1_TC18)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br><br>**Goal:** chip purchase, Purchase Reversal, then the Totals Request.<br><br>**File:** `TD-TC-001229.step3.totals.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105). ✅<br><br>**Step 2:** **Segment 105 (Totals), Length `101`.** **Prompt Code** = `990` ✅; **Totals Date** = `111111` ✅; **Hardware / Software / Firmware Version** = `3W92CYI0` / `PWPVVWSL` / `BF8NGGH9` ⚠️; **Sequence Number** = `012292`; **Currency Code** = `840`; **Grand Total** = `00000000` ⚠️; **Card Label** = `7740` ❌; **Card Type Total Count** = `00001` ❌ (S.No 4); **Card Type Total Amount** = `00000000` ⚠️.<br><br>**Step 3: What is wrong.** **Card Label** = `7740`; Element 13 allows `CC` for MasterCard. ❌<br><br>**Step 4: Corrected version.** Card Label `CC  ` ❌→✅; Segment 105 length recalculated.

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**62 TCs** (of 74 with a Totals Request)<br>TC-001229 to TC-001230 (2 TCs)<br>TC-001258 to TC-001259 (2 TCs)<br>TC-001290 to TC-001291 (2 TCs)<br>TC-001318 to TC-001319 (2 TCs)<br>TC-001345 to TC-001346 (2 TCs)<br>TC-001372 to TC-001373 (2 TCs)<br>TC-001404 to TC-001405 (2 TCs)<br>TC-001431 to TC-001432 (2 TCs)<br>TC-001478 to TC-001480 (3 TCs)<br>TC-001494 to TC-001496 (3 TCs)<br>… 16 more ranges (every TC is in `defect_register.csv`)

</td>
<td align="left" valign="top">

**Test data defect**<br>(totals do not follow §9.2)

</td>
<td align="left" valign="top">

**The counts and amounts in the Totals Request do not add up from the transactions sent earlier in the same flow.**<br><br>**§9.2** (p.72): *"A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total."* *"A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total."* *"A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."*<br><br>All 62 files send the same fixed values - Card Type Total Count `00001`, Card Type Total Amount `00000000`, Grand Total `00000000` - whatever the flow sent before. These values are listed as `awaiting_client_value` (*CARD_LABEL_MISSING*), but they are derived from the flow, not supplied by the client.<br><br>Checked with the framework's §9.2 totals rule on every flow; the example below was re-checked by hand. (Whether an approved Authorization Only stays in the `AO` bucket after its completion is not stated in ATL105; 20 flows depend on it.)<br><br>**Fix:** compute each bucket and the Grand Total from the flow's approved legs as §9.2 describes.

</td>
<td align="left" valign="top">

**Test case:** **TC-001229** (BR1_TS1_TC18)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br><br>**Goal:** chip purchase $15.00, Purchase Reversal $15.00, then the Totals Request.<br><br>**File:** `TD-TC-001229.step1.purchase.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5184578770532820`; **Card Discretionary Block Data** = `270220125484306` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012291` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `338797254226836078993395…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `PGOD7P47WVAPN3J6RZMXDR40…` (984 characters) ❌ (S.No 1)<br><br>**File:** `TD-TC-001229.step2.reversal.json`, status `pending_sme`<br><br>**Step 5:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 6:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5184578770532820`; **Card Discretionary Block Data** = `2702` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012291` ; **Approval Number** = `UFWS5Y` ⚠️ (run-time link to step 1); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 7:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**File:** `TD-TC-001229.step3.totals.json`, status `pending_sme`<br><br>**Step 8:** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105). ✅<br><br>**Step 9:** **Segment 105 (Totals), Length `101`.** **Prompt Code** = `990` ✅; **Totals Date** = `111111` ✅; **Hardware / Software / Firmware Version** = `3W92CYI0` / `PWPVVWSL` / `BF8NGGH9` ⚠️; **Sequence Number** = `012292`; **Currency Code** = `840`; **Grand Total** = `00000000` ✅; **Card Label** = `7740` ❌ (S.No 3); **Card Type Total Count** = `00001` ❌; **Card Type Total Amount** = `00000000` ✅.<br><br>**Step 10: What is wrong.** Step 1 adds count +1, amount +$15.00; step 2 (reversal) subtracts count -1, amount -$15.00 (§9.2). The bucket nets to count 0 and amount 0, but the file sends count `00001` with amount `00000000`. ❌<br><br>**Step 11: Corrected version.** Card Type Total Count `00000` (or the bucket left out), amount `00000000`, Grand Total `00000000`. ❌→✅

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**26 TCs**<br>• 20 Sequence Number / Terminal Identifier negatives on EMV flows:<br>TC-001217 to TC-001220 (4 TCs)<br>TC-001246 to TC-001249 (4 TCs)<br>TC-001469 to TC-001472 (4 TCs)<br>TC-001485 to TC-001488 (4 TCs)<br>TC-001634 to TC-001635 (2 TCs)<br>TC-001643 to TC-001644 (2 TCs)<br>• 4 field-level negatives: TC-001838, TC-001839, TC-001841, TC-001842<br>• 2 Mail/Phone entry-mode negatives: TC-001613, TC-001614

</td>
<td align="left" valign="top">

**Test design defect**<br>(negative test breaks more than one rule)

</td>
<td align="left" valign="top">

**Negative TCs that should break exactly one rule break two or more**, so a decline may come from the extra fault.<br><br>• 20 negatives change only Sequence Number or Terminal Identifier in the follow-on step, but their EMV step 1 also carries the invalid Segment 130 data (S.No 1-2).<br>• TC-001838: Table `AAA` targeted; also EMV Chip Data and EMV Additional Information invalid (S.No 1-2)<br>• TC-001839: Table 005 data targeted (983 bytes); also Table 005 Length left empty, and S.No 1-2<br>• TC-001841: EMV Card Sequence Number `AAA` targeted; also EMV Chip Data and EMV Additional Information invalid<br>• TC-001842: EMV Chip Data targeted; also EMV Additional Information invalid. ⚠️ The target itself is unclear: 1,000 hex characters = 500 bytes with Length `500`, which is within the 999-byte maximum (Element 190)<br>• TC-001613 / TC-001614 send chip entry modes `05` / `07` in a Mail/Phone Authorization Only without Segment 130 (**§12.20** p.270: *"It always appears in Data Section No. 3 of an EMV Financial Transaction Request."*).<br><br>Also: 4 Mail/Phone negatives (TC-001593, TC-001594, TC-001622, TC-001623) use Transaction Type `6` in the completion step (S.No 13).<br><br>**Fix:** build each negative from a valid message and change only the target field, recalculating lengths.

</td>
<td align="left" valign="top">

**Test case:** **TC-001217** (BR1_TS1_TC7)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br><br>**Goal:** change only the Sequence Number of the follow-on step.<br><br>**File:** `TD-TC-001217.step1.purchase.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5132435997373244`; **Card Discretionary Block Data** = `310320106977430` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012171` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `243615932914280852936632…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `TP78KVIWAAM6BV2NQVBYYLZI…` (984 characters) ❌ (S.No 1)<br><br>**File:** `TD-TC-001217.step2.reversal.json`, status `pending_sme`<br><br>**Step 5:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 6:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5132435997373244`; **Card Discretionary Block Data** = `3103` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `000002` ❌ (intended); **Approval Number** = `DZ6CR0` ⚠️ (run-time link); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 7:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 8: What is wrong.** The intended violation (step 2 Sequence Number differs from step 1; Element 86, p.409) is there, but step 1 also breaks Element 118 and Element 190. ❌<br><br>**Step 9: Corrected version.** Valid Segment 130 in step 1 (S.No 1-2); keep only the Sequence Number change. ❌→✅

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**74 TCs** (48 'already closed' + 26 issuer-decline)<br>• 15 × Time-out Reversal x2 (after the original is closed)<br>• 15 × Cancellation x2 (after the original is closed)<br>• 8 × Purchase Reversal x2 (after the original is closed)<br>• 8 × Purchase/Capture (card issuer declines)<br>• 8 × Void of a Merchandise Return x2 (after the original is closed)<br>• 8 × Merchandise Return (card issuer declines)<br>• 8 × Balance Inquiry (card issuer declines)<br>• 2 × Mail/Phone Reversal x2 (after the original is closed)<br>• 2 × Mail/Phone Purchase (card issuer declines)<br>Source: `conformance_audit\defect_register.csv` (`CONF_G7_NEGATIVE_UNLABELLED`)

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(negative names no violated rule)

</td>
<td align="left" valign="top">

**74 negative TCs expect a decline (Response Code `1`) but do not say which spec rule makes the request fail.**<br><br>The run's own conformance audit reports them as *business-level negative … names no violated rule*; `violated_element_name` is empty and `spec_basis` is only the transaction-type code list (Appendix G p.546, *"8 Purchase reversal Purchase reversal/void"*).<br><br>**'Already closed' (48):** expected `1` at tier `FLAG`, name ends *(to confirm)*. ATL105 states this only for a TOR, **§2.3.1** (p.40): *"BUYPASS declines a TOR request as an unmatched reversal when BUYPASS has not received the original financial transaction request related to the TOR; or when the original financial transaction has already been reversed."* No such sentence exists for a second Purchase Reversal, Cancellation, Void of a Merchandise Return or Mail/Phone Reversal.<br><br>**Issuer declines (26):** the request is valid; the decline needs an issuer test card that is not supplied (`ISSUER_OUTCOME_PROFILE_MISSING` on 65 TCs, S.No 20).<br><br>**Fix:** TOR x2 → cite §2.3.1; other x2 flows → SME decision before keeping the decline; issuer declines → label as issuer-outcome tests.

</td>
<td align="left" valign="top">

**Test case:** **TC-001226** (BR1_TS1_TC15)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm)"*<br><br>**Goal:** reverse an approved chip purchase, then send the same reversal again.<br><br>**File:** `TD-TC-001226.step1.purchase.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5158551592631387`; **Card Discretionary Block Data** = `271220113374827` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012261` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `731214059380019175591214…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `0OYTKZNGHPUDGQKEVY3RQ221…` (984 characters) ❌ (S.No 1)<br><br>**File:** `TD-TC-001226.step2.reversal.json`, status `pending_sme`<br><br>**Step 5:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 6:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5158551592631387`; **Card Discretionary Block Data** = `2712` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012261` ; **Approval Number** = `LHFM2E` ⚠️ (run-time link to step 1); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 7:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**File:** `TD-TC-001226.step3.reversal.json`, status `pending_sme`<br><br>**Step 8:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 9:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5158551592631387`; **Card Discretionary Block Data** = `2712` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012261` ; **Approval Number** = `BRSUBM` ⚠️ (run-time link to step 1); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 10:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 11: What is wrong.** Steps 2 and 3 are the same Purchase Reversal (`8020`, same Account Number, Sequence Number and amount); both Approval Numbers are run-time links to step 1, so at run time step 3 repeats step 2. The TC names no rule for the expected decline. ⚠️<br><br>**Step 12: Conclusion.** Name the rule or move to SME (Open item).

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**6 TCs**<br>TC-001613 → entry mode `05`<br>TC-001614 → entry mode `07`<br>TC-001615 → entry mode `02`<br>TC-001616 → entry mode `91`<br>TC-001617 → entry mode `79`<br>TC-001618 → entry mode `82`

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(negative with no spec basis)

</td>
<td align="left" valign="top">

**Mail/Phone Authorization Only sent with a card-present entry mode is expected to be declined, but no ATL105 sentence says so.**<br><br>The TCs cite only §10.1.1 (p.81, *Manual entry is allowed on a credit card transaction*) and p.83 (supported credit transactions); the expected `1` is tier `FLAG`, name ends *(to confirm)*. Appendix J (p.638-639) lists `05`, `07`, `02`, `91`, `79`, `82` as valid PAN entry modes; no sentence restricting them on Mail/Phone transactions was found in the 2026-4 text.<br><br>**Fix:** cite the rule that forbids these entry modes on Mail/Phone transactions, or move the TCs to SME.

</td>
<td align="left" valign="top">

**Test case:** **TC-001615** (BR1_TS19_TC26)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm)"*<br><br>**Goal:** Mail/Phone Authorization Only with entry mode 02 (swipe).<br><br>**File:** `TD-TC-001615.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `B` + `020` (Mail/Phone Authorization Only, Credit) ✅; **Account Number** = `5172675192990935`; **Card Discretionary Block Data** = `320210195102940` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `016151` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `021` (Length `003`) ⚠️ (intended)<br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 4: What is wrong.** The message is well formed; the expected decline has no stated spec basis. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**68 scenarios with no TCs** (no TD files exist)<br>• 10 × `@GENERAL_RETAIL-UNATTENDED`<br>• 10 × `@HOSPITALITY-UNATTENDED`<br>• 10 × `@SUPERMARKET-UNATTENDED`<br>• 28 × `@UTILITIES-ATTENDED`<br>• 10 × `@UTILITIES-UNATTENDED`<br>Source: `test_cases\coverage_report.json`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred)

</td>
<td align="left" valign="top">

**68 of 170 planned scenarios (40%) produced no test cases.**<br><br>Every one has the reason *deferred_pending_sme: context … waits for an SME decision (scenario listed, test cases deferred)*.<br><br>**Fix:** SME decides per context whether MasterCard credit is accepted there; then generate the TCs or record the exclusion.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** `TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED`<br><br>**Step 1: Is there a TC?** No TC in `test_cases.jsonl` has this scenario id.<br><br>**Step 2: Why not?** `coverage_report.json`: *deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)*.<br><br>**Step 3: What is tested instead?** The attended General Retail scenario `TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT` (e.g. TC-001211). ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Entry modes never used by a positive TC:** `80`, `86`, `95`<br>Expected by the run: `01`, `02`, `05`, `07`, `10`, `79`, `80`, `82`, `86`, `90`, `91`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec entry modes never tested)

</td>
<td align="left" valign="top">

**Appendix J entry modes 80, 86, 95 are never tested.**<br><br>**Appendix J** (p.638): *"80 Chip card capable – unaltered track data read (used for contact EMV fall back to swiped)"*; *"86 Dual interface contactless chip to contact chip"*; *"95 Integrated circuit card (ICC) read – CVV data unreliable"*.<br><br>`coverage_report.json` → `dimension_codes.entry_mode.missing` lists the same three. All chip-fallback TCs use `79` (fallback to manual); fallback to swipe (`80`) is not tested.<br><br>**Fix:** add positive TCs for `80`, `86`, `95` (each a copy of the chip purchase with Table 005 changed).

</td>
<td align="left" valign="top">

**Test case:** **TC-001354** (BR1_TS6_TC1)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved"*<br><br>**Goal:** the chip-fallback purchase; an `80` test is this message with Table 005 = `801` and swiped track data.<br><br>**File:** `TD-TC-001354.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `072`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5158882165652850`; **Card Discretionary Block Data** = `1128` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `013541` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `791` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 4: Conclusion.** Only `79` is covered. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**29 planned TCs not generated**<br>• 2 × `AUTH_ONLY-EMV_CONTACT`<br>• 2 × `AUTH_ONLY-EMV_CONTACTLESS`<br>• 2 × `AUTH_ONLY-MAGSTRIPE`<br>• 2 × `AUTH_ONLY-CONTACTLESS_MAGSTRIPE`<br>• 2 × `AUTH_ONLY-MANUAL`<br>• 2 × `AUTH_ONLY-EMV_FALLBACK`<br>• 2 × `AUTH_ONLY-CREDENTIAL_ON_FILE`<br>• 2 × `AUTH_ONLY-CONTACTLESS_MOBILE`<br>Source: `test_cases\test_case_skips.json` → `plan_skips`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(planned tests dropped by the generator)

</td>
<td align="left" valign="top">

**29 planned tests were dropped because the generator could not decide where a spec rule applies** (reason *RULE_PLACEMENT: … (undecided): spec judge placement is disputed*).<br><br>Rules involved: `BR-84-8` (21), `BR-368-2` (21), `BR-40-5` (21), `BR-409-1` (21), `BR-89-10` (13), `BR-368-7` (8), `BR-87-3` (8), `BR-84-6` (8), `BR-84-9` (8). They come from the partial-approval, reversal and time-out pages (pp.40, 84, 87, 89, 368, 409 of the rule ids).<br><br>**Fix:** resolve the placement of these rules (SME), then regenerate the dropped tests.

</td>
<td align="left" valign="top">

**Example:** scenario `TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT`, template `G-FR-5c568dff78`<br><br>**Step 1:** no TC with this template exists in `test_cases.jsonl`.<br><br>**Step 2:** `test_case_skips.json` gives *RULE_PLACEMENT: BR-368-7 (undecided): spec judge placement is disputed: confirm pass disagrees: ('terminal_or_device', False, 'any', 'partial', 'F', '', 'genera…*. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**324 request rules**, 0 tested by their own TC

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 324 request rules linked to this BR has a test case of its own**; all 324 are only referenced on happy-path TCs (`coverage_report.json` → `rules`).<br><br>A rule referenced on a happy path proves only that one valid message is accepted; a broken value of that rule is never sent (the run's 102 single-rule negatives are 96 Sequence Number / Terminal Identifier follow-ons and 6 Mail/Phone entry-mode tests; plus 5 field-level negatives).<br><br>**Fix:** add single-rule negatives for the mandatory Segment 100/111/130 rules (lengths, value domains, Appendix J/E/G codes).

</td>
<td align="left" valign="top">

**Example:** `coverage_report.json` → `rules`: `linked_request_rules` = 324, `tested_by_own_test_case` = 0, `referenced_on_happy_paths` = 324, `response_check_rules` = 7.<br><br>**Conclusion.** Coverage gap. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**38 TCs**<br>TC-001218<br>TC-001247<br>TC-001276<br>TC-001307<br>TC-001334<br>TC-001361<br>TC-001388<br>TC-001420<br>… 30 more ranges (every TC is in `defect_register.csv`)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(same terminal on follow-ons)

</td>
<td align="left" valign="top">

**Terminal Identifier negatives on non-TOR follow-ons rest on a rule ATL105 states only for TORs.**<br><br>**§2.3.1** (p.40): *"A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR."*<br><br>These TCs send a Purchase Reversal, Cancellation, completion, Void of a Merchandise Return or Mail/Phone Reversal from another terminal and expect a decline (`FLAG`, *to confirm*). The matching Sequence Number negatives are backed by **Element 86** (p.409): *"In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original transaction request."*<br><br>**Action:** SME confirms whether BUYPASS declines these follow-ons when sent from another terminal.

</td>
<td align="left" valign="top">

**Test case:** **TC-001218** (BR1_TS1_TC8)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br><br>**Goal:** chip purchase, then a Purchase Reversal from another terminal.<br><br>**File:** `TD-TC-001218.step2.reversal.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5127289933132439`; **Card Discretionary Block Data** = `3208` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012181` ; **Approval Number** = `CGMP8E` ⚠️ (run-time link); **Terminal Identifier** = `JX41894821002` ⚠️ (intended: `…002` vs `…001`); **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 4: Conclusion.** Message well formed; spec basis for the decline not stated. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**10 TCs**<br>TC-001593<br>TC-001594<br>TC-001596<br>TC-001599<br>TC-001601<br>TC-001622<br>TC-001623<br>TC-001625<br>TC-001628<br>TC-001630

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(Mail/Phone completion code)

</td>
<td align="left" valign="top">

**A Mail/Phone Authorization Only (`B`) is completed with Transaction Type `6` (Mail/Phone Purchase).**<br><br>**Appendix G** (p.545): *"0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"*; *"6 Mail/Phone Purchase Mail/Telephone order"*. ATL105 names no Mail/Phone completion code; §10.1 (p.83) lists Mail/Phone Purchase, Mail/Phone Authorization Only and Mail/Phone Reversal, but no Mail/Phone completion.<br><br>**Action:** BUYPASS confirms the Prompt Code for completing a Mail/Phone Authorization Only (`6020` or `0020`).

</td>
<td align="left" valign="top">

**Test case:** **TC-001596** (BR1_TS19_TC7)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved"*<br><br>**Goal:** Mail/Phone Authorization Only, then its completion.<br><br>**File:** `TD-TC-001596.step2.completion.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `6` + `020` (Mail/Phone Purchase, Credit) ⚠️; **Account Number** = `5187819165290195`; **Card Discretionary Block Data** = `2702` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `015961` ; **Approval Number** = `WD0LI3` ⚠️ (run-time link); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `011` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 4: Conclusion.** Completion code not decided by the spec. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**84 TCs** (every entry mode `10` TC)<br>TC-001381<br>TC-001383 to TC-001409 (27 TCs)<br>TC-001411 to TC-001412 (2 TCs)<br>TC-001454 to TC-001467 (14 TCs)<br>TC-001560 to TC-001574 (15 TCs)<br>TC-001619 to TC-001632 (14 TCs)<br>… 2 more ranges (every TC is in `defect_register.csv`)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(credential-on-file expiry format)

</td>
<td align="left" valign="top">

**Stored-credential (entry mode `10`) requests send the expiry as MMYY; ATL105 also says stored card data is sent as YYMM.**<br><br>**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*.<br>**§10.1.8.2** (p.94): *"Expiration Date (Field format: YYMM)"* - for card data the merchant keeps.<br><br>**Action:** BUYPASS confirms the expiry format for credential-on-file requests.

</td>
<td align="left" valign="top">

**Test case:** **TC-001381** (BR1_TS7_TC1)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br><br>**Goal:** a credential-on-file request.<br><br>**File:** `TD-TC-001381.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `072`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5195232215977896`; **Card Discretionary Block Data** = `0329` ⚠️ (MMYY or YYMM?); **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `013811` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `078`:** ✅<br>• Table `005` POS Entry Mode = `101` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100100004` (Length `010`) <br>• Table `032` POS Additional Data = `08001C` (Length `006`) <br>• Table `049` Additional Information Request = `021C` (Length `004`) <br>• Table `056` Token data = `0904C101` (Length `008`) <br><br>**Step 4: Conclusion.** Expiry format not decided. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**20 TCs**<br>TC-001471 to TC-001472 (2 TCs)<br>TC-001474 to TC-001476 (3 TCs)<br>TC-001479<br>TC-001482<br>TC-001487 to TC-001488 (2 TCs)<br>TC-001490 to TC-001492 (3 TCs)<br>… 4 more ranges (every TC is in `defect_register.csv`)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(EMV completion without Segment 130)

</td>
<td align="left" valign="top">

**The completion of an EMV Authorization Only is sent as a plain Financial Transaction Request without Segment 130.**<br><br>**§10.14.2.4** (p.161): *"EMV data is not required on Reversal transactions."* - ATL105 says nothing about completions.<br><br>**Action:** BUYPASS confirms whether a completion of an EMV authorization carries Segment 130.

</td>
<td align="left" valign="top">

**Test case:** **TC-001471** (BR1_TS11_TC5)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br><br>**Goal:** EMV Authorization Only, then its completion.<br><br>**File:** `TD-TC-001471.step2.completion.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ⚠️ (no Segment 130)<br><br>**Step 2:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5142241186628630`; **Card Discretionary Block Data** = `2802` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `000002` ; **Approval Number** = `5FHIYL` ⚠️ (run-time link); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 4: Conclusion.** Not decided by the spec. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**222 TCs** accept more than one Response Code<br>Response-code tiers in the run: `ASSERT` 258, `INFER` 177, `FLAG` 164

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(expected Response Code not decided)

</td>
<td align="left" valign="top">

**The expected answer is a set of codes (for example *any of 0, 2*) instead of the one code BUYPASS returns.**<br><br>**Element 83** (p.403-404) has a separate approval code per transaction kind: *"0 Approved—Purchase/Capture"*, *"2 Approved—Authorization only"*.<br><br>Only tier `ASSERT` expectations are grounded in a spec value; `INFER` and `FLAG` are generator guesses.<br><br>**Action:** BUYPASS states the expected code per transaction (or a reference run supplies it).

</td>
<td align="left" valign="top">

**Test case:** **TC-001222** (BR1_TS1_TC11)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br><br>**Goal:** chip purchase, then Purchase Reversal.<br><br>**Step 1: Expected response.** `["0", "2"]` (tier `INFER`). ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**69 TCs**<br>TC-001413<br>TC-001415 to TC-001422 (8 TCs)<br>TC-001424 to TC-001436 (13 TCs)<br>TC-001438 to TC-001439 (2 TCs)<br>TC-001575 to TC-001589 (15 TCs)<br>TC-001691 to TC-001698 (8 TCs)<br>… 11 more ranges (every TC is in `defect_register.csv`)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(tokenization)

</td>
<td align="left" valign="top">

**The generator could not decide whether Segment 123 is sent.** Each TC lists: *step 1: segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 required (p.267)? Which token data does the client's mobile test wallet supply?…*<br><br>**Action:** SME answers SME-SEG-123; regenerate the affected requests.

</td>
<td align="left" valign="top">

**Test case:** **TC-001413** (BR1_TS8_TC1)<br><br>**Step 1:** `awaiting_inputs` lists SME-SEG-123. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**599 TCs**<br>Terminal Identifiers: `JX41894821001` (822 files), `VZ15598162001` (105 files), `JX41894821002` (48 files), `BM11912622001` (21 files), `KC47645707001` (21 files), `QU36070249001` (14 files), `JX00894821001` (2 files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(placeholder terminal)

</td>
<td align="left" valign="top">

**Every request uses a generated Terminal Identifier, not one set up at BUYPASS.**<br><br>**Element 102** (p.417): *"The Terminal Identifier must be assigned by and set up at BUYPASS."*<br><br>`awaiting_inputs`: *Terminal Identifier of merchant &lt;Mxx&gt; registered with the host (merchants.json terminal_id); &lt;value&gt; is a same-layout generated value*; `merchant_provenance` = `placeholder` for all 599 TCs. (TC-001281/-282 deliberately use State Code `00` with/without the Country Subdivision table, p.583 - correct.)<br><br>**Action:** client supplies the registered terminals.

</td>
<td align="left" valign="top">

**Test case:** **TC-001211** (BR1_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** basic chip purchase (Segment 100 only).<br><br>**Step 1: Segment 100.** **Terminal Identifier** = `JX41894821001` ⚠️; **Segment Length** = `083` ✅ (17 fields + 17 Field Separators).<br><br>**Step 2: Conclusion.** Waiting for the client value.

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**111 TCs**<br>• Segment 102: 35 TCs<br>• Segment 104: 35 TCs<br>• Segment 104: 76 TCs<br>• Segment 108: 111 TCs<br>• Segment 114: 111 TCs<br>• Segment 153: 111 TCs

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(merchant capabilities)

</td>
<td align="left" valign="top">

**Optional segments are left out because the merchant's capabilities are not known.**<br><br>• Segment 102: *Is the merchant a fuel merchant?*<br>• Segment 104: *Does the merchant capture purchase-card data?*<br>• Segment 104: *Purchase-card*<br>• Segment 108: *Does the merchant run loyalty with the payment?*<br>• Segment 114: *Does the merchant send SKU data?*<br>• Segment 153: *Is the merchant entitled to First Data provisioned Network Tokens?*<br><br>**Action:** client answers the capability questions (`merchants.json` → `capabilities`); regenerate.

</td>
<td align="left" valign="top">

**Test case:** **TC-001725** (BR1_TS47_TC1)<br><br>**Step 1:** `awaiting_inputs` lists the pending segments. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**76 TCs**<br>• 55 issuer-decline / issuer-outcome TCs<br>• 21 partial-approval flows

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(test-card data)

</td>
<td align="left" valign="top">

**The expected outcome depends on a test card that is not supplied.**<br><br>• 55 TCs carry `ISSUER_OUTCOME_PROFILE_MISSING` (*a test card / simulator rule for which the issuer returns …*); their inline Account Number is empty while the file has a generated PAN (65 legs).<br>• 21 flows expect Response Code `F` (partial approval) in step 1. **Element 121** (p.440): *"the network can approve an amount that is less than the amount in the Authorization request; and BUYPASS will send a Partial Approval response."*<br><br>**Action:** client supplies decline / partial-approval test cards or simulator triggers.

</td>
<td align="left" valign="top">

**Test case:** **TC-001482** (BR1_TS11_TC15)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined"*<br><br>**Goal:** authorization, then a Purchase/Capture the issuer declines.<br><br>**Step 1: Expected response.** Response Code `1` (`ASSERT`) - only reachable with an issuer-decline test card. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

21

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

**Test case:** **TC-001229** (BR1_TS1_TC18)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br><br>**Goal:** Totals Request at the end of the flow.<br><br>**File:** `TD-TC-001229.step3.totals.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105). ✅<br><br>**Step 2:** **Segment 105 (Totals), Length `101`.** **Prompt Code** = `990` ✅; **Totals Date** = `111111` ✅; **Hardware / Software / Firmware Version** = `3W92CYI0` / `PWPVVWSL` / `BF8NGGH9` ⚠️; **Sequence Number** = `012292`; **Currency Code** = `840`; **Grand Total** = `00000000` ; **Card Label** = `7740` ❌ (S.No 3); **Card Type Total Count** = `00001` ❌ (S.No 4); **Card Type Total Amount** = `00000000` .<br><br>**Step 3: Conclusion.** Versions awaited from the client. ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**All 599 TCs**<br>• 578 × `pending_sme`<br>• 21 × `blocked_verification`:<br>TC-001224 to TC-001225 (2 TCs)<br>TC-001253 to TC-001254 (2 TCs)<br>TC-001285 to TC-001286 (2 TCs)<br>TC-001313 to TC-001314 (2 TCs)<br>TC-001340 to TC-001341 (2 TCs)<br>TC-001367 to TC-001368 (2 TCs)<br>TC-001399 to TC-001400 (2 TCs)<br>TC-001426 to TC-001427 (2 TCs)<br>… 5 more ranges (every TC is in `defect_register.csv`)

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**No TC of the run is executable yet.**<br><br>• 578 TCs are `pending_sme`; every TC has a `FACT_RESOLUTION_CONFIG_MISSING` ticket (`program_requirements`: 599, `emv_profile`: 143, `card_label`: 74) - the generator's `fact_resolution.json` input was missing, which also caused S.No 2-4.<br>• 21 TCs failed the generator's own verification (`REJECTED_FINAL`): *RULE_CHECK_UNEVALUABLE: LEG-NONFUEL-AMOUNT-MAX-LENGTH (value_length_max) could not be read from the composed message* - all partial-approval flows whose step 2 amount is a run-time link.<br><br>**Action:** supply `fact_resolution.json` and the client inputs, re-run the generator, re-verify the partial-approval flows.

</td>
<td align="left" valign="top">

**Test case:** **TC-001224** (BR1_TS1_TC13)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br><br>**Goal:** partially approved chip purchase, then a Purchase Reversal for the approved amount.<br><br>**File:** `TD-TC-001224.step1.purchase.json`, status `blocked_verification`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5159723897430984`; **Card Discretionary Block Data** = `290620118694557` ; **Nonfuel Amount** = `1500` ($15.00) ; **Sequence Number** = `012241` ; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br>• Table `030` POS Condition Code = `0100000004` (Length `010`) <br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025` ❌ (S.No 2)<br>• **EMV Chip Data Length** = `999` ❌ (S.No 2); **EMV Chip Data** = `143569369311823384472415…` (999 characters) ❌ (S.No 2)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `R4TMUL6KFUVUX4ALID3IEOII…` (984 characters) ❌ (S.No 1)<br><br>**File:** `TD-TC-001224.step2.void.json`, status `blocked_verification`<br><br>**Step 5:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 6:** **Segment 100 (Standard Message), Length `077`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5159723897430984`; **Card Discretionary Block Data** = `2906` ; **Nonfuel Amount** = `750` ($7.50) ⚠️ (run-time link: step 1 Approved Amount); **Sequence Number** = `012241` ; **Approval Number** = `Z8SPSX` ⚠️ (run-time link); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1` ✅.<br><br>**Step 7:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051` (Length `003`) <br>• Table `031` Terminal Capability = `12` (Length `002`) <br><br>**Step 8: Why it is blocked.** `REJECTED_FINAL`: *RULE_CHECK_UNEVALUABLE: LEG-NONFUEL-AMOUNT-MAX-LENGTH (value_length_max) could not be read from the composed message*. ⚠️

</td>
</tr>
</tbody>
</table>
