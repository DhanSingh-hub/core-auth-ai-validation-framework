# MasterCard Credit Partial Run ATL105 (08-12-2026): Defect Summary - SAMPLE (ATL105 2026-4)

> **SAMPLE** - layout check only. It shows one row of each group; the full report will list every defect of the run.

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

`mastercard_credit\test_data` - **1,033 files**; every TC reference resolves (1,033 legs opened). The TC inline request equals the file for Prompt Code / Account Number / Nonfuel Amount / Sequence / Approval Number in every leg, except Account Number in 65 issuer-decline TCs (inline empty: test card awaited)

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

No comparison with any earlier run. The ATL105 compendium, the knowledge base and the earlier `md_files` sheets were **not** used as a source; every rule below is quoted from the 2026-4 text and checked against its PDF page

</td>
</tr>
<tr>
<td align="left" valign="top">

Framework knowledge applied

</td>
<td align="left" valign="top">

`regression-artifact-validator` segment-length rules (Segment 100 p.223, Segment 111, Segment 130 p.270: Field Separator positions), re-checked against the 2026-4 text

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

`mc_evidence.py` (checks every TC and TD file) and `evidence.json`; delivered with the full report

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The **Prompt Code** in Segment 100 = 1-character Transaction Type (Appendix G) + 3-character Card Type (Appendix E; `020` = Credit, p.521). A multi-step flow has one file per step (`TD-TC-<id>.step<n>.<role>.json`). Signs: ❌ = defect in this field, ⚠️ = open item (client value or SME decision), ✅ = checked and correct, ❌→✅ = corrected value.

**Program scope:** every rule is applied only to MasterCard credit. Values the run declares as stand-ins (`test_data_meta\<file>.meta.json` → `valueSubstitutions`: `runtime_link` or `awaiting_client_value`) are open items, not defects, unless they break the element's own layout.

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

the TC is built, scoped or labelled wrongly (wrong expected result, scenario not supported for the card, negative with no or several violations, wrong spec basis)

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

## Summary

- **1 BR (BR3 MasterCard Credit)**, **599 TCs**, **1,033 test-data files** (1,033 legs checked).
- Wire format of Segments 100 and 111 is sound: Segment Length, Number of Segments and table lengths add up in every file; the only length faults are inside deliberate negative tests.
- The main problems are **EMV Segment 130 content** (random EMV Additional Information in all 148 EMV files), **negatives without a stated rule**, **deferred scenarios**, and **no TC being executable yet** (missing `fact_resolution.json` and client inputs).

### Key findings across the run

<table>
<thead>
<tr>
<th align="left" valign="top">Pattern</th>
<th align="left" valign="top">TCs</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

EMV Additional Information is random data instead of `EMVYES`/`EMVNOT` (Element 118; Appendix T)

</td>
<td align="left" valign="top">

144

</td>
</tr>
<tr>
<td align="left" valign="top">

Negative TCs expect a decline but name no violated rule (run's own audit `CONF_G7_NEGATIVE_UNLABELLED`)

</td>
<td align="left" valign="top">

74

</td>
</tr>
<tr>
<td align="left" valign="top">

Scenarios deferred for an SME decision, no TCs (68 of 170 scenarios)

</td>
<td align="left" valign="top">

- (68 scenarios)

</td>
</tr>
<tr>
<td align="left" valign="top">

Generated Terminal Identifier awaiting the client's BUYPASS terminal (Element 102)

</td>
<td align="left" valign="top">

599

</td>
</tr>
<tr>
<td align="left" valign="top">

No TC executable: `pending_sme` / `blocked_verification`

</td>
<td align="left" valign="top">

599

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

1-5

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

1

</td>
<td align="left" valign="top">

5

</td>
</tr>
</tbody>
</table>

## Defect table

Each row lists the TCs (ranges for long lists). Column 5 walks through one real test-data file.

### BR3 - MasterCard Credit (S.No 1-5)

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

**144 TCs / 148 TD files** (every EMV Financial Transaction Request of the run)<br>TC-001211<br>TC-001213 to TC-001220 (8 TCs)<br>TC-001222 to TC-001232 (11 TCs)<br>TC-001234 to TC-001236 (3 TCs)<br>TC-001238 to TC-001240 (3 TCs)<br>TC-001242 to TC-001249 (8 TCs)<br>TC-001251 to TC-001261 (11 TCs)<br>TC-001263 to TC-001265 (3 TCs)<br>TC-001267 to TC-001268 (2 TCs)<br>TC-001468 to TC-001480 (13 TCs)<br>… 21 more ranges (full list in the full report)<br>(each → `TD-TC-<id>.json` or its `step1` file)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV Additional Information not in Appendix T layout)

</td>
<td align="left" valign="top">

**Every EMV chip request sends 984 random characters as EMV Additional Information instead of the EMV Table Data value `EMVYES` / `EMVNOT`.**<br><br>**Element 118 EMV Additional Information** (p.439): *"When EMV Additional Information Indicator has a value of 001, EMV table data is included here."*<br><br>**Appendix T EMV Table Data** (p.701): Table ID `001`, *Len.: 6*; *"EMVYES This code indicates that the device is able to receive EMV Table Data."* *"EMVNOT This code indicates that the device is unable to receive EMV Table Data."*<br><br>In all 148 files: Indicator `001`, Length `984`, data = 984 random upper-case letters and digits (for example `XPXZRQBX814S3CAQ0ZNJ…`). The sidecar (`test_data_meta\<file>.meta.json`) gives this field `dataSource: platform_default` and does **not** list it in `valueSubstitutions`, so it is not a declared stand-in. Segment 130 Segment Length is calculated with the 984 characters, so it is wrong too once the field is corrected.<br><br>**Fix:** send Indicator `001`, Length `006`, Information `EMVYES` (device can receive EMV Table Data) and recalculate the Segment 130 length (`2034` → `1056` for the example).

</td>
<td align="left" valign="top">

**Test case:** **TC-001211** (BR1_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** the basic EMV contact chip purchase, approved.<br><br>**File:** `TD-TC-001211.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5193551182961217`; **Card Discretionary Block Data** = `300620102903748`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `012111`; **Terminal Identifier** = `JX41894821001` ⚠️ (generated, client value awaited); **Partial Approval Indicator** = `1`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051`<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025`<br>• **EMV Chip Data Length** = `999`; **EMV Chip Data** = `087110981577386682953891…` (999 digits) ⚠️ (declared stand-in, client value awaited)<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `XPXZRQBX814S3CAQ0ZNJ63H6…` (984 characters) ❌<br><br>**Step 5: What is wrong.** **EMV Additional Information** = 984 random characters with Length `984`; for Indicator `001` Appendix T allows only `EMVYES` / `EMVNOT` (6 characters). The Segment 130 Segment Length counts the wrong 984 characters.<br><br>**Step 6: Corrected version.** EMV Additional Information Indicator `001` ✅, Length `006` ✅, Information `EMVYES` ✅; Segment 130 Segment Length `2034` → `1056` ❌→✅. Everything else unchanged.

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**74 TCs** (48 'already closed' flows + 26 issuer-decline flows)<br>• 15 × Time-out Reversal x2 (second one after the original is closed)<br>• 15 × Cancellation x2 (second one after the original is closed)<br>• 8 × Purchase Reversal x2 (second one after the original is closed)<br>• 8 × Purchase/Capture (card issuer declines)<br>• 8 × Void of a Merchandise Return x2 (second one after the original is closed)<br>• 8 × Merchandise Return (card issuer declines)<br>• 8 × Balance Inquiry (card issuer declines)<br>• 2 × Mail/Phone Reversal x2 (second one after the original is closed)<br>• 2 × Mail/Phone Purchase (card issuer declines)<br>Source: `conformance_audit\defect_register.csv` (code `CONF_G7_NEGATIVE_UNLABELLED`)

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(negative names no violated rule)

</td>
<td align="left" valign="top">

**74 negative TCs expect a decline (Response Code `1`) but do not say which spec rule makes the request fail.**<br><br>The run's own conformance audit (`conformance_audit\audit.md`) reports all of them as *business-level negative … names no violated rule*. Each TC has an empty `violated_element_name`, and its `spec_basis` is only the transaction-type code list (for example Appendix G p.546, *"8 Purchase reversal Purchase reversal/void"*).<br><br>**'Already closed' flows (48):** the expected `1` is tier `FLAG` and the name ends in *(to confirm)*. ATL105 2026-4 states this outcome only for a time-out reversal, §2.3.1 (p.40): *"BUYPASS declines a TOR request as an unmatched reversal when BUYPASS has not received the original financial transaction request related to the TOR; or when the original financial transaction has already been reversed."* No equivalent sentence was found for a second Purchase Reversal, Cancellation or Void of a Merchandise Return.<br><br>**Issuer-decline flows (26):** the request is a normal, valid message; the decline must come from a test card the issuer declines, and that card is not supplied (`ISSUER_OUTCOME_PROFILE_MISSING` on 65 TCs).<br><br>**Fix:** for TOR x2 cite §2.3.1 as the violated rule; for the other x2 flows get an SME decision before keeping a decline expectation; for issuer declines label them as issuer-outcome tests that need a client test card.

</td>
<td align="left" valign="top">

**Test case:** **TC-001226** (BR1_TS1_TC15)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm)"*<br><br>**Goal:** reverse an approved chip purchase, then send the same reversal again after the purchase is already reversed.<br><br>**File:** `TD-TC-001226.step1.purchase.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5158551592631387`; **Card Discretionary Block Data** = `271220113374827`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `012261`; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051`<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌ (row 1)<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025`<br>• **EMV Chip Data Length** = `999`; **EMV Chip Data** = `731214059380019175591214…` (999 digits) ⚠️<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `0OYTKZNGHPUDGQKEVY3RQ221…` (984 characters) ❌ (row 1)<br><br>**File:** `TD-TC-001226.step2.reversal.json`, status `pending_sme`<br><br>**Step 5:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 6:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5158551592631387`; **Card Discretionary Block Data** = `2712`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `012261`; **Approval Number** = `LHFM2E` ⚠️ (stand-in for *ApprovalNumber from step 1 response*); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1`.<br><br>**Step 7:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051`<br>• Table `031` Terminal Capability = `12`<br><br>**File:** `TD-TC-001226.step3.reversal.json`, status `pending_sme`<br><br>**Step 8:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 9:** **Segment 100 (Standard Message), Length `078`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5158551592631387`; **Card Discretionary Block Data** = `2712`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `012261`; **Approval Number** = `BRSUBM` ⚠️ (stand-in for *ApprovalNumber from step 1 response*); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1`.<br><br>**Step 10:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051`<br>• Table `031` Terminal Capability = `12`<br><br>**Step 11: What is wrong.** The three files are well formed. Steps 2 and 3 are the same Purchase Reversal (`8020`, same Account Number, Sequence Number and amount); both Approval Numbers are run-time links to the step 1 response, so at run time step 3 is an exact repeat of step 2. The TC expects step 3 to be declined, but names no rule, and the 2026-4 text states the 'already reversed' decline only for a TOR (§2.3.1). ⚠️<br><br>**Step 12: Conclusion.** Open with SME: confirm the host's answer to a repeated Purchase Reversal, or drop the decline expectation.

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**68 scenarios with no TCs** (no TD files exist)<br>• 10 × `@GENERAL_RETAIL-UNATTENDED`<br>• 10 × `@HOSPITALITY-UNATTENDED`<br>• 10 × `@SUPERMARKET-UNATTENDED`<br>• 28 × `@UTILITIES-ATTENDED`<br>• 10 × `@UTILITIES-UNATTENDED`<br>Source: `test_cases\coverage_report.json`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred)

</td>
<td align="left" valign="top">

**68 of 170 planned scenarios (40%) produced no test cases.**<br><br>Source: `mastercard_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`. Every one has the reason *deferred_pending_sme: context … waits for an SME decision (scenario listed, test cases deferred)*.<br><br>Deferred contexts: `GENERAL_RETAIL-UNATTENDED` (10), `HOSPITALITY-UNATTENDED` (10), `SUPERMARKET-UNATTENDED` (10), `UTILITIES-ATTENDED` (28), `UTILITIES-UNATTENDED` (10).<br><br>**Fix:** SME decides per context whether MasterCard credit is accepted there; then generate the TCs or record the exclusion.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** `TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED`<br><br>**Step 1: Is there a TC?** No TC in `test_cases.jsonl` has this scenario id, so no `TD-TC-…json` exists.<br><br>**Step 2: Why not?** `coverage_report.json` gives: *deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)*.<br><br>**Step 3: What is tested instead?** The same purchase is tested only in the attended General Retail context (`TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT`, e.g. TC-001211). ⚠️<br><br>**Step 4: Conclusion.** Coverage gap until the SME decision is recorded.

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**599 TCs** list the Terminal Identifier as awaited<br>Terminal Identifiers used: `JX41894821001` (748 files), `VZ15598162001` (105 files), `JX41894821002` (48 files), `BM11912622001` (21 files), `KC47645707001` (21 files), `QU36070249001` (14 files), `JX00894821001` (2 files)<br>(74 Totals Request files have no Segment 100)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(placeholder terminal)

</td>
<td align="left" valign="top">

**Every request uses a generated Terminal Identifier, not a terminal set up at BUYPASS.**<br><br>**Element 102 Terminal Identifier** (p.417): *"The Terminal Identifier must be assigned by and set up at BUYPASS."*<br><br>Each of these TCs lists in `awaiting_inputs`: *Terminal Identifier of merchant &lt;Mxx&gt; registered with the host (merchants.json terminal_id); &lt;value&gt; is a same-layout generated value*. `merchant_provenance` is `placeholder` for all 599 TCs. This is not a test data defect: it is a declared stand-in.<br><br>**Action:** client supplies the BUYPASS-registered Terminal Identifier for each merchant (M01, …); the Segment 100 length is then recalculated.

</td>
<td align="left" valign="top">

**Test case:** **TC-001211** (BR1_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** the basic EMV contact chip purchase (Segment 100 only shown).<br><br>**Step 1: Segment 100.** **Terminal Identifier** = `JX41894821001` ⚠️ (generated; `awaiting_inputs` lists it); **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Segment Length** = `083` ✅ (17 fields + 17 Field Separators).<br><br>**Step 2: Conclusion.** Waiting for the client's Terminal Identifier; nothing to fix in the test data.

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**All 599 TCs**<br>• 578 × `pending_sme`<br>• 21 × `blocked_verification`:<br>TC-001224 to TC-001225 (2 TCs)<br>TC-001253 to TC-001254 (2 TCs)<br>TC-001285 to TC-001286 (2 TCs)<br>TC-001313 to TC-001314 (2 TCs)<br>TC-001340 to TC-001341 (2 TCs)<br>TC-001367 to TC-001368 (2 TCs)<br>TC-001399 to TC-001400 (2 TCs)<br>TC-001426 to TC-001427 (2 TCs)<br>… 5 more ranges (full list in the full report)

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**No TC of the run is executable yet.**<br><br>• 578 TCs have status `pending_sme`; every TC carries a `FACT_RESOLUTION_CONFIG_MISSING` ticket (`program_requirements`, 599 TCs) because the generator's `fact_resolution.json` input was missing.<br>• 21 TCs were rejected by the generator's own verification (`REJECTED_FINAL`): *RULE_CHECK_UNEVALUABLE: LEG-NONFUEL-AMOUNT-MAX-LENGTH (value_length_max) could not be read from the composed message*. All are partial-approval flows whose step 2 amount is a run-time link to the step 1 Approved Amount.<br><br>**Action:** supply `fact_resolution.json` and the client inputs, re-run the generator, and re-check the 21 partial-approval flows.

</td>
<td align="left" valign="top">

**Test case:** **TC-001224** (BR1_TS1_TC13)<br><br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br><br>**Goal:** partially approved chip purchase, then a Purchase Reversal for the approved amount.<br><br>**File:** `TD-TC-001224.step1.purchase.json`, status `blocked_verification`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `5159723897430984`; **Card Discretionary Block Data** = `290620118694557`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `012241`; **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:** ✅<br>• Table `005` POS Entry Mode = `051`<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `2034`** ❌ (row 1)<br>• **CA Public Key File Checksum** = `2012091700000100000102171`; **EMV Card Sequence Number** = `025`<br>• **EMV Chip Data Length** = `999`; **EMV Chip Data** = `143569369311823384472415…` (999 digits) ⚠️<br>• **EMV Additional Information Indicator** = `001`; **Length** = `984`; **EMV Additional Information** = `R4TMUL6KFUVUX4ALID3IEOII…` (984 characters) ❌ (row 1)<br><br>**File:** `TD-TC-001224.step2.void.json`, status `blocked_verification`<br><br>**Step 5:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 6:** **Segment 100 (Standard Message), Length `077`.** **Prompt Code** = `8` + `020` (Purchase Reversal, Credit) ✅; **Account Number** = `5159723897430984`; **Card Discretionary Block Data** = `2906`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `750` ($7.50) ⚠️ (stand-in for the step 1 Approved Amount); **Sequence Number** = `012241`; **Approval Number** = `Z8SPSX` ⚠️ (stand-in for the step 1 Approval Number); **Terminal Identifier** = `JX41894821001` ⚠️; **Partial Approval Indicator** = `1`.<br><br>**Step 7:** **Segment 111 (Variable Information), Length `026`:** ✅<br>• Table `005` POS Entry Mode = `051`<br>• Table `031` Terminal Capability = `12`<br><br>**Step 8: Why it is blocked.** Verification status `REJECTED_FINAL`: *RULE_CHECK_UNEVALUABLE: LEG-NONFUEL-AMOUNT-MAX-LENGTH (value_length_max) could not be read from the composed message*. The step 2 Nonfuel Amount is only known after the step 1 response, so the generator could not check its maximum length. ⚠️<br><br>**Step 9: Conclusion.** Not executable until re-verified.

</td>
</tr>
</tbody>
</table>
