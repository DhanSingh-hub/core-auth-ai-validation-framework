# Consolidated defect report template (all BRs) - ATL105 2026-5, request level

> **Since 2026-12-14** the framework writes the consolidated sheet as `total_Consildated_BR_Defect.md` / `.html` in the run output folder (no `Consolidated_Defect_Report.*`). Its binding layout is section 5.3 of [ATL105_Full_Run_Validation_Prompt.md](../../../../../ATL105_Full_Run_Validation_Prompt.md); this template is kept for reference.

**Output file:** `consolidated\Consolidated_Defect_Report.md` in the run output folder (see [README.md](README.md), section 9). The HTML version `Consolidated_Defect_Report.html` shows the same content, plus per-BR bars in the dashboard ([html-report-layout.md](html-report-layout.md)).

This is the consolidated variant of [defect-report-template.md](defect-report-template.md). Everything defined there applies unless this file says otherwise. That includes the fragments, the rendering rules and the placeholder dictionary.

**What changes in the consolidated variant:**
- **One defect = one section across all BRs.** A defect is a rule-level group with one stable defect ID, so a defect found in several BRs appears once, with one table.
- **One `<tr>` per affected BR** inside each defect table. Each row carries that BR's own test-case list, counts and worked example.
- **Continuous S.No** across the whole sheet.
- **Identical description in every row of a defect:** the Defect type and Description cells are the same in every row of that defect.
- **A cross-BR dashboard** with one row for every BR of the run.

## 1. Template

- The `<tr>` … `</tr>` block inside a defect table repeats **once per affected BR** (rule 3.2).
- The `## Defect {{N}}` block repeats once per defect (rule 3.1).
- The HTML comment shows the format of one `{{QUOTE_LINES}}` item, exactly as in the per-BR template. It is not emitted.

````markdown
# {{RUN_NAME}} - Consolidated ({{N_BR}} BRs): Defect Report - test data, test design and BR / scenario defects (Spec BUYPASS_Platform_ATL105_Message 2026-5, request level)

<table><thead><tr><th>Item</th><th>Value</th></tr></thead><tbody>
<tr><td>Run</td><td>[{{RUN_NAME}}](<{{REL_PATH_RUN}}>) - {{N_BR}} BRs (folder, build and per-BR report of every BR in the cross-BR dashboard)</td></tr>
<tr><td>Artifacts validated</td><td>{{N_BR}} BRs · {{N_SCN}} scenarios · {{N_TC}} test cases ({{N_POS}} positive / {{N_NEG}} negative) · {{N_TD}} test data files</td></tr>
<tr><td>Coverage of this validation</td><td>L1 rules: {{L1_TD}}/{{N_TD}} TD files, {{L1_TC}}/{{N_TC}} TCs ({{N_RULES}} rules) · L3 AI class review: {{L3_TC}}/{{N_TC}} TCs ({{N_CLASSES}} classes) · L2 AI cluster review: {{L2_CL}}/{{N_CLUSTERS}} clusters · exceptions: {{COVERAGE_EXCEPTIONS}}</td></tr>
<tr><td>Specification</td><td>BUYPASS ATL105 Message Format Specifications 2026-5 ({{SPEC_DATE}}, {{SPEC_PAGES}} PDF pages), SHA-256 `{{SPEC_SHA256}}`; "PDF p.N (x-y)" = PDF page N, printed page x-y</td></tr>
<tr><td>Sources not used</td><td>{{EXCLUDED_SOURCES}}</td></tr>
<tr><td>Scope</td><td>{{SCOPE_STATEMENT}}</td></tr>
<tr><td>Result</td><td>{{N_DEFECTS}} defects ({{N_DEF_TD}} test data · {{N_DEF_DSN}} test design · {{N_DEF_BRS}} BR / scenario) in {{N_BR_AFFECTED}} of {{N_BR}} BRs, {{N_TC_AFFECTED}} test cases and {{N_TD_AFFECTED}} test data files; {{N_ROWS}} defect rows (one per defect and affected BR); High {{N_HIGH}} · Medium {{N_MED}} · Low {{N_LOW}}</td></tr>
<tr><td>How the defects were found</td><td>{{EXECUTION_RECORD}}</td></tr>
<tr><td>Changes since previous run</td><td>{{RUN_DIFF}}</td></tr>
<tr><td>Manual validation</td><td>{{MANUAL_GUIDE}}</td></tr>
<tr><td>Signs used</td><td>✅ verified · ❌ defect, then → expected value and defect ID · 🎯 negative test target · *(stand-in)* format-only · *(runtime link)* filled at execution</td></tr>
</tbody></table>

**How to read the example test data:** {{READING_GUIDE}}

**Confirmation gates:** {{GATES}}

## Cross-BR dashboard
| # | BR | Build | Test cases | Test data files | Defects | High | Medium | Low | Test cases affected | Test data files affected | Coverage L1 / L3 | Per-BR report |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
{{DASHBOARD_ROWS}}

## Defect summary
| Defect type | High | Medium | Low | Total | BRs | Test cases | Test data files |
|---|---:|---:|---:|---:|---:|---:|---:|
{{SUMMARY_ROWS}}

## Defect numbers in this sheet
| # | Defect ID | Defect | Defect type | Severity | BRs | S.No | Test cases | Test data files |
|---|---|---|---|---|---:|---|---:|---:|
{{INDEX_ROWS}}

---

## Defect {{N}}: {{DEFECT_TITLE}}

<table><thead><tr><th>S.No</th><th>Test cases / test data included</th><th>Defect type</th><th>Description</th><th>Example test data</th></tr></thead><tbody>
<tr>
<td>{{S_NO}}</td>
<td>**BR `{{BR_FOLDER}}`** ({{BR_DISPLAY_ID}}) · [per-BR report](<{{BR_REPORT_LINK}}>)<br>**{{TC_COUNT}} TCs · {{TD_COUNT}} test data files** ({{POS}} positive / {{NEG}} negative; steps: {{STEP_KINDS}})<br>**Example:** {{EX_TC}} → [{{EX_FILE}}](<{{EX_FILE_LINK}}>)<br><details><summary>All {{TC_COUNT}} test cases</summary>{{TC_RANGES}}</details></td>
<td>**{{DEFECT_TYPE}}**<br>({{SHORT_TAG}})<br>`{{DEFECT_ID}}` · {{SEVERITY}}</td>
<td>**{{HEADLINE}}**<br><br>**Rule:** {{RULE_TEXT}}<br><br>**Why this is a defect:** {{WHY}}<br><br>**Effect:** {{EFFECT}}<br><br>**Fix:** {{FIX}}<br><br>**Review:** {{REVIEW_SUMMARY}}<br><br>**Specification check (ATL105 2026-5):**<br>{{QUOTE_LINES}}</td>
<td>**Worked example - {{TC_ID}}** ({{TC_DISPLAY_ID}}) · {{POLARITY}}<br>**Name:** *{{TC_NAME}}*<br>**Test case design:** {{TC_DESIGN}}<br>**Files:** {{FILES}}<br><br>{{STEP_FIELD_DUMPS}}<br><br>**What is wrong.** Step {{K}} **{{SEGMENT}} → {{FIELD}}** - **Actual:** `{{ACTUAL}}` · **Expected:** {{EXPECTED}}<br>**Corrected version.** {{CORRECTION}}<br>**Check by hand:** [{{FILE}}](<{{FILE_LINK}}>) → `{{JSON_POINTER}}` → PDF p.{{PDF_PAGE}}</td>
</tr>
</tbody></table>

<!-- QUOTE_LINES item: **{{SECTION}}**, PDF p.{{PDF_PAGE}} ({{PRINTED_PAGE}}): *"{{VERBATIM_QUOTE}}"* ✅ - [open PDF p.{{PDF_PAGE}}](<{{PDF_LINK}}#page={{PDF_PAGE}}>) -->

---
Generated by {{ENGINE}} {{ENGINE_VERSION}} · rule book {{RULEBOOK_VERSION}} (`{{RULEBOOK_SHA}}`) · run `{{RUN_ID}}` · {{TIMESTAMP}}
````

## 2. Fragments specific to the consolidated variant

All other fragments are defined in [defect-report-template.md](defect-report-template.md), section 2. In the header they are computed over all BRs; in columns 2 and 5 they are computed for the row's BR.

### 2.1 `{{DASHBOARD_ROWS}}`

One row for **every BR of the run**, including BRs without defects, in ascending BR folder order. A Total row follows:

```markdown
| {{I}} | `{{BR_FOLDER}}` ({{BR_DISPLAY_ID}}) | `{{BUILD_ID}}` | {{BR_N_TC}} | {{BR_N_TD}} | {{BR_N_DEFECTS}} | {{BR_N_HIGH}} | {{BR_N_MED}} | {{BR_N_LOW}} | {{BR_N_TC_AFFECTED}} | {{BR_N_TD_AFFECTED}} | {{BR_L1_TC}}/{{BR_N_TC}} · {{BR_L3_TC}}/{{BR_N_TC}} | [report](<{{BR_REPORT_LINK}}>) |
| | **Total** | | {{N_TC}} | {{N_TD}} | {{N_DEFECTS}} | {{N_HIGH}} | {{N_MED}} | {{N_LOW}} | {{N_TC_AFFECTED}} | {{N_TD_AFFECTED}} | {{L1_TC}}/{{N_TC}} · {{L3_TC}}/{{N_TC}} | |
```

- A BR's Defects and severity columns count the defects present in that BR.
- The Total row counts **distinct** defects. It is not the sum of the BR rows, because one defect can be present in many BRs.
- The numbers in a BR's row equal the header of that BR's per-BR report (L5 checks this).

### 2.2 `{{SUMMARY_ROWS}}`

Same order and rules as the per-BR summary, plus a BRs column:

```markdown
| {{TYPE_LABEL}} | {{TYPE_HIGH}} | {{TYPE_MED}} | {{TYPE_LOW}} | {{TYPE_TOTAL}} | {{TYPE_BR}} | {{TYPE_TC}} | {{TYPE_TD}} |
| **Total** | {{N_HIGH}} | {{N_MED}} | {{N_LOW}} | {{N_DEFECTS}} | {{N_BR_AFFECTED}} | {{N_TC_AFFECTED}} | {{N_TD_AFFECTED}} |
```

### 2.3 `{{INDEX_ROWS}}`

One row per defect, in defect order:

```markdown
| {{N}} | `{{DEFECT_ID}}` | {{DEFECT_TITLE}} | {{DEFECT_TYPE}} | {{SEVERITY}} | {{N_BR_DEF}} | {{S_NO_FIRST}}-{{S_NO_LAST}} | {{TC_COUNT_ALL}} | {{TD_COUNT_ALL}} |
```

### 2.4 `{{REVIEW_SUMMARY}}` (defect level, identical in every row)

```markdown
L2: {{N_DEF_CLUSTERS}} cluster(s) in {{N_BR_DEF}} BRs, {{N_DEF_EXAMPLES}} stratified example(s) opened, all CONFIRMED · origin: {{ORIGIN}}
```

### 2.5 `{{RUN_DIFF}}`

The per-BR format, with the row level added:

```markdown
vs run `{{PREV_RUN_ID}}`: New {{N_NEW}} · Still present {{N_STILL}} · Fixed {{N_FIXED}} defects; rows (defect × BR): New {{R_NEW}} · Still present {{R_STILL}} · Fixed {{R_FIXED}}; instances: New {{I_NEW}} · Still present {{I_STILL}} · Fixed {{I_FIXED}}<details><summary>Defect IDs</summary>New: {{NEW_IDS}}<br>Still present: {{STILL_IDS}}<br>Fixed: {{FIXED_IDS}}</details>
```

### 2.6 `{{MANUAL_GUIDE}}`

```markdown
Look up any test case in its BR's test case register or HTML test case view (links in the cross-BR dashboard). Record Agree / Disagree / Unsure + note in the HTML and use "Export my verification notes (.md)"; in this consolidated HTML, defect and test case IDs are exported with their BR. Optional cross-BR suggested order: [Manual_Verification_Queue.md](<Manual_Verification_Queue.md>).
```

### 2.7 `{{COVERAGE_EXCEPTIONS}}`

The per-BR format, with every exception prefixed by its BR: `` `{{BR_FOLDER}}`: {{ARTIFACT}} - {{REASON}} ``.

## 3. Rules

### 3.1 Defects and their order
- A defect is identified by its stable defect ID, which is derived from the rule ID. All BRs' instances of one rule form one defect.
- Defects are ordered as in the per-BR template (rule 3.1), using `{{TC_COUNT_ALL}}` for the count criterion.
- `{{N}}` numbers the defects in that order. This numbering is not the same as any per-BR report's; the defect ID links them.

### 3.2 Rows
- Each defect table has one `<tr>` per affected BR, in ascending BR folder order.
- **S.No is continuous** over the whole sheet. The first defect's rows are numbered from 1, and each following defect continues from the previous defect's last S.No. The last S.No equals `{{N_ROWS}}`.
- Column 1 is the row's `{{S_NO}}`.
- Column 2 is the row's BR: its folder, its own test cases (`{{TC_COUNT}}`, `{{TD_COUNT}}`, `{{POS}}`, `{{NEG}}`, `{{STEP_KINDS}}`, `{{TC_RANGES}}`) and its worked example.
- Columns 3 and 4 are **identical in every row** of the defect, character for character. They come from the rule book, the quote checker and fragment 2.4. L5 compares them across rows.
- Column 5 is the BR's worked example. It is selected with the per-BR rule 3.2 among that BR's clusters, so it is the same worked example as in that BR's per-BR report.
- BR / scenario defects use the record variant of the per-BR rule 3.8 in columns 2 and 5.

### 3.3 Counting
- Test case IDs are unique only within a BR. `{{N_TC_AFFECTED}}`, `{{TC_COUNT_ALL}}` and `{{TYPE_TC}}` therefore count distinct (BR, test case) pairs.
- Test data file counts likewise count distinct (BR, file) pairs.
- `{{N_TC}}`, `{{N_TD}}`, `{{N_SCN}}` and the coverage figures are sums over all BRs of the run.
- `{{N_CLASSES}}` and `{{N_CLUSTERS}}` are sums of the per-BR figures, because classes and clusters are built per BR.

### 3.4 Consistency with the per-BR reports
- Every (defect, BR) row matches the per-BR report of that BR: same defect ID, same counts, same test case list, same worked example.
- The consolidated report is rendered from the same per-BR findings stores. The consolidated `run_record.json` holds the SHA-256 of each per-BR `run_record.json`.
- A BR whose per-BR run did not complete is listed in the dashboard with `not run` in every count column. It is also named in `{{STAGES_NOT_EXECUTED}}`.

## 4. Placeholder dictionary

Placeholders not listed here have the meaning given in [defect-report-template.md](defect-report-template.md), section 4. In the header they are computed over all BRs; in columns 2 and 5 they are computed for the row's BR.

| Placeholder | Meaning | Source |
|---|---|---|
| `{{N_BR}}` | BRs in the run | L0 inventory of every BR |
| `{{REL_PATH_RUN}}` | Relative link from the report to the delivery run folder | L0 inventory |
| `{{N_BR_AFFECTED}}` | BRs with at least one reported defect | Findings stores |
| `{{N_ROWS}}` | Defect rows (defect × affected BR); equals the last S.No | Findings stores |
| `{{DASHBOARD_ROWS}}` | Fragment 2.1 | Per-BR run records, findings stores, coverage ledgers |
| `{{I}}` | Row number in the dashboard | Renderer |
| `{{BUILD_ID}}` | Build identifier of the BR in that dashboard row | As in the per-BR template |
| `{{BR_N_TC}}`, `{{BR_N_TD}}` | Test cases / test data files of the BR | Per-BR L0 inventory |
| `{{BR_N_DEFECTS}}`, `{{BR_N_HIGH}}`, `{{BR_N_MED}}`, `{{BR_N_LOW}}` | Defects present in the BR, total and by severity | Per-BR findings store |
| `{{BR_N_TC_AFFECTED}}`, `{{BR_N_TD_AFFECTED}}` | Distinct affected test cases / test data files of the BR | Per-BR findings store |
| `{{BR_L1_TC}}`, `{{BR_L3_TC}}` | Test cases of the BR covered by L1 / by an L3 class verdict | Per-BR coverage ledger |
| `{{BR_REPORT_LINK}}` | Relative link to the BR's `{{BR_FOLDER}}_Defect_Report.md` | Renderer |
| `{{TYPE_BR}}` | BRs affected by defects of that type | Findings stores |
| `{{N_BR_DEF}}` | BRs in which the defect is present | Findings stores |
| `{{S_NO_FIRST}}`, `{{S_NO_LAST}}` | First and last S.No of the defect's rows | Rule 3.2 |
| `{{TC_COUNT_ALL}}`, `{{TD_COUNT_ALL}}` | Distinct (BR, test case) / (BR, test data file) pairs affected by the defect | Findings stores |
| `{{S_NO}}` | Continuous serial number of the row | Rule 3.2 |
| `{{R_NEW}}`, `{{R_STILL}}`, `{{R_FIXED}}` | Defect rows (defect × BR) by diff state | This run's and the previous run's findings stores |
