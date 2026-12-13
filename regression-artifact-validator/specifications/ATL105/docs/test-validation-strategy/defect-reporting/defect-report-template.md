# Defect report template (per BR) - ATL105 2026-5, request level

**Output file:** `{{BR_FOLDER}}\Defect_Report.md` in the dated run output folder (see [README.md](README.md), section 9). The static HTML version `Defect_Report.html` shows the same content ([html-report-layout.md](html-report-layout.md)). **Binding since 2026-12-13:** defects only - no Agree / Disagree, no verification controls; `{{STEP_FIELD_DUMPS}}` is the complete test data JSON of every step, written exactly as delivered, with `// ❌ ACTUAL ... → ✅ EXPECTED ...` on each defective line (HTML: the line is highlighted).

**Rendered by code only:**
- values are re-read from the in-scope files;
- counts come from `findings.jsonl`, `coverage_ledger.csv` and `run_record.json`;
- wording comes from the approved rule book;
- quotes come from the rule book and are re-verified by the quote checker in this run.

No AI-written text and nothing from an earlier report or run appears in the output (no carry-over).

## 1. Template

The skeleton below is Appendix A1 of the plan, unchanged.
- The block from `## Defect {{N}}: {{DEFECT_TITLE}}` to its closing `</tbody></table>` is rendered **once per defect** (section 3.1).
- The HTML comment shows the format of one `{{QUOTE_LINES}}` item (section 2.4). It is not emitted.

````markdown
# {{RUN_NAME}} - {{BR_FOLDER}} ({{BR_DISPLAY_ID}} {{BR_NAME}}): Defect Report - test data, test design and BR / scenario defects (Spec BUYPASS_Platform_ATL105_Message 2026-5, request level)

<table><thead><tr><th>Item</th><th>Value</th></tr></thead><tbody>
<tr><td>Run</td><td>[{{RUN_NAME}}](<{{REL_PATH_BR}}>) - BR `{{BR_FOLDER}}` ({{BR_DISPLAY_ID}}, build `{{BUILD_ID}}`)</td></tr>
<tr><td>Artifacts validated</td><td>{{N_BR}} BR · {{N_SCN}} scenarios · {{N_TC}} test cases ({{N_POS}} positive / {{N_NEG}} negative) · {{N_TD}} test data files</td></tr>
<tr><td>Coverage of this validation</td><td>L1 rules: {{L1_TD}}/{{N_TD}} TD files, {{L1_TC}}/{{N_TC}} TCs ({{N_RULES}} rules) · L3 AI class review: {{L3_TC}}/{{N_TC}} TCs ({{N_CLASSES}} classes) · L2 AI cluster review: {{L2_CL}}/{{N_CLUSTERS}} clusters · exceptions: {{COVERAGE_EXCEPTIONS}}</td></tr>
<tr><td>Specification</td><td>BUYPASS ATL105 Message Format Specifications 2026-5 ({{SPEC_DATE}}, {{SPEC_PAGES}} PDF pages), SHA-256 `{{SPEC_SHA256}}`; "PDF p.N (x-y)" = PDF page N, printed page x-y</td></tr>
<tr><td>Sources not used</td><td>{{EXCLUDED_SOURCES}}</td></tr>
<tr><td>Scope</td><td>{{SCOPE_STATEMENT}}</td></tr>
<tr><td>Result</td><td>{{N_DEFECTS}} defects ({{N_DEF_TD}} test data · {{N_DEF_DSN}} test design · {{N_DEF_BRS}} BR / scenario) in {{N_TC_AFFECTED}} test cases and {{N_TD_AFFECTED}} test data files; High {{N_HIGH}} · Medium {{N_MED}} · Low {{N_LOW}}</td></tr>
<tr><td>How the defects were found</td><td>{{EXECUTION_RECORD}}</td></tr>
<tr><td>Changes since previous run</td><td>{{RUN_DIFF}}</td></tr>
<tr><td>Manual validation</td><td>{{MANUAL_GUIDE}}</td></tr>
<tr><td>Signs used</td><td>✅ verified · ❌ defect, then → expected value and defect ID · 🎯 negative test target · *(stand-in)* format-only · *(runtime link)* filled at execution</td></tr>
</tbody></table>

**How to read the example test data:** {{READING_GUIDE}}

**Confirmation gates:** {{GATES}}

## Defect summary
| Defect type | High | Medium | Low | Total | Test cases | Test data files |
|---|---:|---:|---:|---:|---:|---:|
{{SUMMARY_ROWS}}

## Defect numbers in this sheet
| # | Defect ID | Defect | Defect type | Severity | Test cases | Test data files |
|---|---|---|---|---|---:|---:|
{{INDEX_ROWS}}

---

## Defect {{N}}: {{DEFECT_TITLE}}

<table><thead><tr><th>S.No</th><th>Test cases / test data included</th><th>Defect type</th><th>Description</th><th>Example test data</th></tr></thead><tbody><tr>
<td>{{N}}</td>
<td>**{{TC_COUNT}} TCs · {{TD_COUNT}} test data files** ({{POS}} positive / {{NEG}} negative; steps: {{STEP_KINDS}})<br>**Example:** {{EX_TC}} → [{{EX_FILE}}](<{{EX_FILE_LINK}}>)<br><details><summary>All {{TC_COUNT}} test cases</summary>{{TC_RANGES}}</details></td>
<td>**{{DEFECT_TYPE}}**<br>({{SHORT_TAG}})<br>`{{DEFECT_ID}}` · {{SEVERITY}}</td>
<td>**{{HEADLINE}}**<br><br>**Rule:** {{RULE_TEXT}}<br><br>**Why this is a defect:** {{WHY}}<br><br>**Effect:** {{EFFECT}}<br><br>**Fix:** {{FIX}}<br><br>**Review:** {{REVIEW_SUMMARY}}<br><br>**Specification check (ATL105 2026-5):**<br>{{QUOTE_LINES}}</td>
<td>**Worked example - {{TC_ID}}** ({{TC_DISPLAY_ID}}) · {{POLARITY}}<br>**Name:** *{{TC_NAME}}*<br>**Test case design:** {{TC_DESIGN}}<br>**Files:** {{FILES}}<br><br>{{STEP_FIELD_DUMPS}}<br><br>**What is wrong.** Step {{K}} **{{SEGMENT}} → {{FIELD}}** - **Actual:** `{{ACTUAL}}` · **Expected:** {{EXPECTED}}<br>**Corrected version.** {{CORRECTION}}<br>**Check by hand:** [{{FILE}}](<{{FILE_LINK}}>) → `{{JSON_POINTER}}` → PDF p.{{PDF_PAGE}}</td>
</tr></tbody></table>

<!-- QUOTE_LINES item: **{{SECTION}}**, PDF p.{{PDF_PAGE}} ({{PRINTED_PAGE}}): *"{{VERBATIM_QUOTE}}"* ✅ - [open PDF p.{{PDF_PAGE}}](<{{PDF_LINK}}#page={{PDF_PAGE}}>) -->

---
Generated by {{ENGINE}} {{ENGINE_VERSION}} · rule book {{RULEBOOK_VERSION}} (`{{RULEBOOK_SHA}}`) · run `{{RUN_ID}}` · {{TIMESTAMP}}
````

## 2. Generated fragments

### 2.1 Repetition

- `## Defect {{N}}` blocks follow the `---` line in defect order (section 3.1), separated by one blank line.
- The footer (`---` and `Generated by …`) is written once, after the last defect block.

### 2.2 `{{SUMMARY_ROWS}}`

One row per defect type, always in the order **Test data defect → Test design defect → BR / scenario defect** (a type without defects shows zeros), then the Total row:

```markdown
| {{TYPE_LABEL}} | {{TYPE_HIGH}} | {{TYPE_MED}} | {{TYPE_LOW}} | {{TYPE_TOTAL}} | {{TYPE_TC}} | {{TYPE_TD}} |
| **Total** | {{N_HIGH}} | {{N_MED}} | {{N_LOW}} | {{N_DEFECTS}} | {{N_TC_AFFECTED}} | {{N_TD_AFFECTED}} |
```

- The severity columns and Total count **defects** (rule-level groups).
- Test cases and Test data files are **distinct** counts. The Total row is the distinct count over all types, not the sum of the rows above it.

### 2.3 `{{INDEX_ROWS}}`

One row per defect, in defect order:

```markdown
| {{N}} | `{{DEFECT_ID}}` | {{DEFECT_TITLE}} | {{DEFECT_TYPE}} | {{SEVERITY}} | {{TC_COUNT}} | {{TD_COUNT}} |
```

### 2.4 `{{QUOTE_LINES}}`

One line per quote of the rule, in rule-book order, joined with `<br>`:

```markdown
**{{SECTION}}**, PDF p.{{PDF_PAGE}} ({{PRINTED_PAGE}}): *"{{VERBATIM_QUOTE}}"* ✅ - [open PDF p.{{PDF_PAGE}}](<{{PDF_LINK}}#page={{PDF_PAGE}}>)
```

- ✅ is written only when the quote checker matched the quote on that PDF page **in this run**. A rule whose quote does not match is not applied, so it produces no reported defect (G1).
- When the match mode is not `exact`, ` ({{MATCH_MODE}})` follows ✅. `{{MATCH_MODE}}` is `nosup`, `loose` or `spans next page` ([severity-and-glossary.md](severity-and-glossary.md)).

### 2.5 `{{STEP_FIELD_DUMPS}}`

One block per step of the worked example, in step order, joined with `<br><br>`:

```markdown
**Step {{K}} · {{STEP_ROLE}} · {{MESSAGE_KIND}}** - [{{FILE}}](<{{FILE_LINK}}>)<br>{{SEGMENT_LINES}}
```

`{{SEGMENT_LINES}}`: one line per segment present in the request, in message order, joined with `<br>`:

```markdown
{{SEGMENT}}: {{FIELD}} `{{VALUE}}` {{SIGN}} · {{FIELD}} `{{VALUE}}` {{SIGN}} · …
```

| State of the value | `{{SIGN}}` |
|---|---|
| Checked by at least one approved rule, no finding | `✅` |
| Has a finding of a reported defect | `❌ → {{EXPECTED}} ({{DEFECT_ID}})` |
| Declared negative test target | `🎯` |
| Stand-in, format correct | `*(stand-in)*` |
| Runtime-linked, format and linkage correct | `*(runtime link)*` |
| Stand-in or runtime link with a finding | `*(stand-in)*` or `*(runtime link)*`, then `❌ → {{EXPECTED}} ({{DEFECT_ID}})` |
| No approved rule applies to the value | nothing |

The dump shows the request side only. Values follow rule 3.4.

### 2.6 `{{TC_RANGES}}`

- All affected test case IDs, each exactly once, in ascending natural order, joined with ` · `.
- A run of IDs with the same prefix and consecutive numeric suffixes, all affected, is written as `{{FIRST_TC}}…{{LAST_TC}}`.

### 2.7 `{{STEP_KINDS}}`

Affected steps grouped by step role and message kind, largest group first, joined with ` · `:

```markdown
{{STEP_ROLE}} {{MESSAGE_KIND}} ×{{COUNT}}
```

A finding located in the test case record and not in a step is counted as `test case ×{{COUNT}}`.

### 2.8 `{{FILES}}`

```markdown
[test_cases.jsonl line {{LINE}}](<{{TC_LINK}}>) · step {{K}} [{{FILE}}](<{{FILE_LINK}}>) · step {{K}} [{{FILE}}](<{{FILE_LINK}}>) · …
```

### 2.9 `{{TC_DESIGN}}`

Copied from the test case record; a missing member is written `(absent)`:

```markdown
{{TEST_TYPE}} · {{N_STEPS}} step(s): {{LEG_CHAIN}} · entry mode {{ENTRY_MODE}} · negative target: {{NEG_TARGET}} · dimensions: {{DIMENSIONS}}
```

- `{{LEG_CHAIN}}`: `{{ROLE}} {{TX_CODE}}` for each declared leg, joined with ` → `.
- `{{NEG_TARGET}}`: `none` for a positive test case, otherwise `🎯 {{TARGET}}`.

### 2.10 `{{CORRECTION}}`

Computed by code from the rule's check. The AI never writes it.

| Check outcome | `{{CORRECTION}}` |
|---|---|
| One correct value, including a derived field recomputed from the step's request | ``{{SEGMENT}} → {{FIELD}} = `{{CORRECTED_VALUE}}` `` |
| A set or a format of allowed values | `{{SEGMENT}} → {{FIELD}}: one of {{ALLOWED_VALUES}}` or `{{SEGMENT}} → {{FIELD}}: {{FORMAT_DESCRIPTOR}}` |
| The field must not be present | `remove {{SEGMENT}} → {{FIELD}}` |
| The field must be present | `add {{SEGMENT}} → {{FIELD}} ({{FORMAT_DESCRIPTOR}})` |
| A wrong or non-verbatim citation | `cite the verbatim 2026-5 text of PDF p.{{PDF_PAGE}}, or remove the citation` |
| A value whose only basis is a non-ATL105 document | `base {{FIELD}} on 2026-5 (PDF p.{{PDF_PAGE}})` |

### 2.11 `{{SHORT_TAG}}`

```markdown
{{FAMILY}} · {{SUBJECT}}
```

`{{FAMILY}}` is the rule family code; `{{SUBJECT}}` is the segment and field, or the record and member for findings outside test data. Both come from the rule book.

### 2.12 `{{REVIEW_SUMMARY}}`

Rendered from the L2 verdict records. The reviewers' free-text reasons stay in `run_record.json` and are never printed.

```markdown
L2: {{N_DEF_CLUSTERS}} cluster(s), {{N_DEF_EXAMPLES}} stratified example(s) opened, all CONFIRMED · origin: {{ORIGIN}}
```

`{{ORIGIN}}` is one of `L1 rule`, `L3 class review → rule`, `L4 exploration → rule`, `verification notes → rule`.

### 2.13 `{{EXECUTION_RECORD}}`

Every part is read from `run_record.json`. A stage that did not run is written `not run`, and it also appears in `{{STAGES_NOT_EXECUTED}}`.

```markdown
L0: {{L0_FILES}} in-scope files hashed (SHA-256), {{L0_PARSED}} parsed · L1: {{N_RULES}} approved rules, {{L1_EVALUATIONS}} rule evaluations, {{L1_FINDINGS}} findings · L2: {{L2_CL}}/{{N_CLUSTERS}} clusters reviewed ({{L2_CONFIRMED}} confirmed, {{L2_REJECTED}} rejected and removed) · L3: {{L3_TC}}/{{N_TC}} test cases in {{N_CLASSES}} classes ({{L3_SINGLE}} single-member), {{L3_CANDIDATES}} candidates → {{L3_RULES}} rules approved and re-run on 100% · L4: {{L4_RECORDS}} full records explored, {{L4_CANDIDATES}} candidates → {{L4_RULES}} rules approved and re-run on 100% · L5: {{L5_RESULT}} · verification notes imported: {{NOTES_METRICS}} · not executed: {{STAGES_NOT_EXECUTED}} · [run_record.json](<run_record.json>)
```

- `{{L5_RESULT}}`: `PASS` or `FAIL - see run_record.json`.
- `{{NOTES_METRICS}}`: `none`, or

  ```markdown
  {{N_NOTES_FILES}} file(s) for run `{{NOTES_RUN_ID}}`: precision {{PRECISION}} (95% Wilson {{WILSON_LOW}}-{{WILSON_HIGH}}, n = {{N_JUDGED}}) · misses {{N_MISSES}} → rules {{MISS_RULE_IDS}} · Disagree analysed {{N_DISAGREE_CLOSED}}/{{N_DISAGREE}}
  ```

  Computed as defined in [verification-notes-format.md](verification-notes-format.md).

### 2.14 `{{RUN_DIFF}}`

```markdown
vs run `{{PREV_RUN_ID}}`: New {{N_NEW}} · Still present {{N_STILL}} · Fixed {{N_FIXED}} defects (instances: New {{I_NEW}} · Still present {{I_STILL}} · Fixed {{I_FIXED}})<details><summary>Defect IDs</summary>New: {{NEW_IDS}}<br>Still present: {{STILL_IDS}}<br>Fixed: {{FIXED_IDS}}</details>
```

- Defect and instance states are computed from the stable IDs of this run and the previous run.
- Each Fixed defect ID is followed by its reason in brackets: `delivery changed`, `rule changed`, `rule retired` or `artifact removed`.
- With no previous run: `First run: no previous run to compare. All {{N_DEFECTS}} defects are New.`

### 2.15 `{{GATES}}`

```markdown
G1 Source {{G1}} · G2 Scope {{G2}} · G3 Program-aware {{G3}} · G4 Intent-aware {{G4}} · G5 Deterministic {{G5}} · G6 AI-confirmed {{G6}} · G7 Cross-checked {{G7}} · G8 Honest execution record {{G8}} · G9 Coverage {{G9}}
```

- Each of `{{G1}}` … `{{G9}}` is `✅ passed`, `❌ failed` or `not run`, exactly as recorded in `run_record.json`.
- G1-G6 are checked per defect. A defect that fails one of them is not in the report, so `✅ passed` means every listed defect passed.
- G7-G9 are run-level.

### 2.16 `{{MANUAL_GUIDE}}`

```markdown
Each worked example contains the complete test data with the defective line marked; check by hand with the file link, the JSON pointer and the PDF page.
```

### 2.17 Fixed texts (renderer constants)

**`{{READING_GUIDE}}`**

> Each worked example shows one test case: its name, its declared design and its files, then the request fields of every step, segment by segment. Each value is followed by its sign: ✅ checked by at least one approved rule and correct; ❌ wrong, followed by → the expected value and the defect ID; 🎯 the declared negative test target (wrong on purpose, never reported); *(stand-in)* judged on format only; *(runtime link)* filled at execution, judged on format and linkage only; no sign: no approved rule applies. `(empty)` is an empty value and `(absent)` a missing field. "What is wrong" names the step, segment and field. "Check by hand" gives the file, the JSON pointer and the 2026-5 page. "PDF p.N (x-y)" is PDF page N, printed page x-y.

**`{{SCOPE_STATEMENT}}`**

> Request level only. Validated: BR (`business_requirements.json`), scenarios (`business_scenarios.json`, `scenario_supporting_rules.json`, `follow_on_leg_combinations.csv`), test cases (`test_cases.jsonl`) and test data (`test_data\*.json`). Not reported: response codes and expected responses; wire conversion by the Provo converter; coverage gaps; open items; a readiness status as a defect in itself (test cases without test data, pending or blocked statuses, awaiting inputs). Test cases and values with a DEV status such as `pending_sme` or `needs_client_input` are validated like all others.

**`{{EXCLUDED_SOURCES}}`**

> ATL105 Reference Compendium; other ATL105 versions and addenda; network and EMV guides; any other document; earlier reports and earlier runs; delivery packaging files, and coverage, open-item, readiness and self-report files.

### 2.18 `{{COVERAGE_EXCEPTIONS}}`

`none`, or every exception by name, joined with ` · ` (inside `<details>` when there are more than `{{MAX_INLINE}}`):

```markdown
{{ARTIFACT}} - {{REASON}}
```

An unparseable test data file is listed here **and** reported as a test data defect.

## 3. Rendering rules

### 3.1 Defect order and numbering
- Sort defects by defect type (Test data → Test design → BR / scenario), then severity (High → Medium → Low), then `{{TC_COUNT}}` descending, then `{{DEFECT_ID}}` ascending.
- `{{N}}` numbers the defects 1 to `{{N_DEFECTS}}` in that order. In the per-BR report each defect table has one row, so its S.No equals `{{N}}`.

### 3.2 Worked example
- The worked example is the first test case (by ID) among the L2-reviewed examples of the defect's largest cluster. An AI reviewer has therefore opened it, and L5 re-opens it.
- `{{EX_TC}}` = `{{TC_ID}}`. `{{EX_FILE}}` and `{{FILE}}` are the file holding that finding.
- `{{K}}`, `{{SEGMENT}}`, `{{FIELD}}`, `{{ACTUAL}}`, `{{EXPECTED}}` and `{{JSON_POINTER}}` come from the same finding.

### 3.3 Counting
- `{{TC_COUNT}}`: distinct test cases with at least one instance of the defect.
- `{{TD_COUNT}}`: distinct test data files with at least one instance. Instances located in `test_cases.jsonl` or in BR / scenario files are not test data files.
- `{{POS}}` + `{{NEG}}` = `{{TC_COUNT}}`, split by declared polarity.
- Header totals are distinct counts over all defects.

### 3.4 Values
- Values are copied character for character from the file into a code span.
- An empty string is written `(empty)`, a missing member `(absent)`, JSON null `null`. Numbers, booleans, arrays and objects are written in their JSON form.
- Values are never shortened in **What is wrong** and **Check by hand**. In `{{STEP_FIELD_DUMPS}}`, a value longer than `{{MAX_VALUE_CHARS}}` characters shows its start and end around `…`, followed by its length.
- Escaping: inside the HTML tables, `&`, `<` and `>` are HTML-escaped. In pipe tables, `|` is written `\|`. A value containing a backtick is wrapped in double backticks.

### 3.5 Markdown inside the HTML tables
CommonMark viewers (VS Code preview, GitHub) show Markdown inside an HTML block literally. Inside `<table>`, the renderer therefore writes:
- `**…**` as `<b>…</b>`;
- `*…*` as `<i>…</i>`;
- `` `…` `` as `<code>…</code>`;
- `[text](<link>)` as `<a href="link">text</a>`.

The visible content is unchanged.

### 3.6 Links
- Links are relative to the report, use `/` and percent-encode spaces in `href`.
- PDF links end in `#page={{PDF_PAGE}}`.
- Links to a test case record end in `#L{{LINE}}` (its line in `test_cases.jsonl`).

### 3.7 Findings located in `test_cases.jsonl` (test design defects)
- `{{FILE}}` and `{{EX_FILE}}` read `test_cases.jsonl line {{LINE}}`. The JSON pointer is relative to that line's record.
- The What-is-wrong line reads ``Test case **{{MEMBER_PATH}} → {{FIELD}}**`` in place of ``Step {{K}} **{{SEGMENT}} → {{FIELD}}**``. `{{MEMBER_PATH}}` is the parent member of the pointer.
- When the member belongs to a step, the line keeps `Step {{K}}` and uses `{{MEMBER_PATH}}` in place of `{{SEGMENT}}`.

### 3.8 BR / scenario defects
The 5-column table keeps its columns. Columns 2 and 5 describe records instead of test cases:

```markdown
<td>**{{REC_COUNT}} {{REC_KIND}} records**<br>**Example:** {{EX_REC}} → [{{EX_FILE}}](<{{EX_FILE_LINK}}>)<br><details><summary>All {{REC_COUNT}} records</summary>{{REC_RANGES}}</details></td>
```

```markdown
<td>**Worked example - {{REC_ID}}** ({{REC_KIND}})<br>**Name:** *{{REC_NAME}}*<br>**Record:** {{REC_SUMMARY}}<br>**Files:** [{{FILE}}](<{{FILE_LINK}}>)<br><br>**What is wrong.** {{REC_KIND}} **{{MEMBER_PATH}} → {{FIELD}}** - **Actual:** `{{ACTUAL}}` · **Expected:** {{EXPECTED}}<br>**Corrected version.** {{CORRECTION}}<br>**Check by hand:** [{{FILE}}](<{{FILE_LINK}}>) → `{{JSON_POINTER}}` → PDF p.{{PDF_PAGE}}</td>
```

For `follow_on_leg_combinations.csv`, the location is `line {{LINE}}, column {{COLUMN}}` instead of a JSON pointer.

### 3.9 A BR with no defect
- The header is rendered as usual; the Result row shows zeros.
- The summary shows zeros.
- The index table is replaced by `No defect found in this run.`
- No defect blocks are written.

### 3.10 Final pass for G7
- L5 cross-checks the rendered report.
- A final pass then writes only `{{G7}}` and `{{L5_RESULT}}`.
- L5 confirms that nothing else changed in that pass.

### 3.11 What never appears
- Response codes or expected responses.
- Manifest or `run_set` names, `test_data_meta`.
- Excluded sources or other spec versions.
- Coverage gaps of the delivery, open items or readiness statements.
- Rejected findings.
- Any term on the run's forbidden-term list.
- Unreplaced placeholders.

The only exception is the two fixed texts `{{EXCLUDED_SOURCES}}` and `{{SCOPE_STATEMENT}}`. They name excluded sources and categories in order to exclude them, and the L5 scan skips them.

## 4. Placeholder dictionary

### 4.1 Header, summary and index

| Placeholder | Meaning | Source |
|---|---|---|
| `{{RUN_NAME}}` | Display name of the delivery run being validated | Run configuration (`run_record.json`) |
| `{{BR_FOLDER}}` | BR folder name in the delivery | L0 inventory |
| `{{BR_DISPLAY_ID}}` | Display identifier of the BR | `business_requirements.json` |
| `{{BR_NAME}}` | Name of the BR | `business_requirements.json` |
| `{{REL_PATH_BR}}` | Relative link from the report to the BR folder of the delivery | L0 inventory |
| `{{BUILD_ID}}` | Build identifier of the delivered BR | Run configuration or an in-scope file that states it, never a manifest; `not recorded` otherwise |
| `{{N_BR}}` | BRs validated (1 in a per-BR report) | L0 inventory |
| `{{N_SCN}}` | Scenarios in `business_scenarios.json` | L0 inventory |
| `{{N_TC}}` | Test cases in `test_cases.jsonl` | L0 inventory |
| `{{N_POS}}`, `{{N_NEG}}` | Test cases by declared polarity | `test_cases.jsonl` |
| `{{N_TD}}` | Files in `test_data\` | L0 inventory |
| `{{L1_TD}}`, `{{L1_TC}}` | Test data files / test cases on which L1 evaluated its rules | Coverage ledger |
| `{{N_RULES}}` | Approved, active rules applied | Run record |
| `{{L3_TC}}` | Test cases covered by an L3 class verdict | Coverage ledger |
| `{{N_CLASSES}}` | Classes formed | Class records |
| `{{L2_CL}}`, `{{N_CLUSTERS}}` | Clusters with an L2 verdict / clusters formed | Run record |
| `{{COVERAGE_EXCEPTIONS}}` | Fragment 2.18 | Coverage ledger |
| `{{SPEC_DATE}}` | Publication date printed in the 2026-5 specification | Spec source manifest |
| `{{SPEC_PAGES}}` | PDF page count of the specification | Spec source manifest |
| `{{SPEC_SHA256}}` | SHA-256 of the specification PDF | Spec source manifest, re-hashed at L0 |
| `{{EXCLUDED_SOURCES}}` | Fixed text 2.17 | Renderer constant |
| `{{SCOPE_STATEMENT}}` | Fixed text 2.17 | Renderer constant |
| `{{N_DEFECTS}}` | Defects reported | Findings store |
| `{{N_DEF_TD}}`, `{{N_DEF_DSN}}`, `{{N_DEF_BRS}}` | Defects by category: test data, test design, BR / scenario | Findings store + rule book |
| `{{N_TC_AFFECTED}}`, `{{N_TD_AFFECTED}}` | Distinct test cases / test data files with at least one reported finding | Findings store |
| `{{N_HIGH}}`, `{{N_MED}}`, `{{N_LOW}}` | Defects by severity | Findings store + rule book |
| `{{EXECUTION_RECORD}}` | Fragment 2.13 | Run record |
| `{{RUN_DIFF}}` | Fragment 2.14 | This run's and the previous run's findings stores |
| `{{MANUAL_GUIDE}}` | Fragment 2.16 | Renderer |
| `{{READING_GUIDE}}` | Fixed text 2.17 | Renderer constant |
| `{{GATES}}` | Fragment 2.15 | Run record |
| `{{SUMMARY_ROWS}}` | Fragment 2.2 | Findings store |
| `{{INDEX_ROWS}}` | Fragment 2.3 | Findings store |

### 4.2 Defect block

| Placeholder | Meaning | Source |
|---|---|---|
| `{{N}}` | Defect number in this sheet; also the S.No of its row | Order 3.1 |
| `{{DEFECT_TITLE}}` | The rule's headline, used as the section title | Rule book `texts.headline` |
| `{{TC_COUNT}}`, `{{TD_COUNT}}` | Affected test cases / test data files (3.3) | Findings store |
| `{{POS}}`, `{{NEG}}` | Affected test cases by declared polarity | Findings store |
| `{{STEP_KINDS}}` | Fragment 2.7 | Findings store |
| `{{EX_TC}}` | Test case of the worked example (= `{{TC_ID}}`) | Selection 3.2 |
| `{{EX_FILE}}`, `{{EX_FILE_LINK}}` | File holding the worked example's finding, and its link | Findings store |
| `{{TC_RANGES}}` | Fragment 2.6 | Findings store |
| `{{DEFECT_TYPE}}` | `Test data defect`, `Test design defect` or `BR / scenario defect` | Rule book `category` |
| `{{SHORT_TAG}}` | Fragment 2.11 | Rule book |
| `{{DEFECT_ID}}` | Stable defect ID, derived from the rule ID: the same rule gives the same defect ID in every BR and every run | Rule book |
| `{{SEVERITY}}` | `High`, `Medium` or `Low` | Rule book `severity` |
| `{{HEADLINE}}` | One-line statement of the defect | Rule book `texts.headline` |
| `{{RULE_TEXT}}` | The 2026-5 rule in plain words | Rule book `texts.rule` |
| `{{WHY}}` | Why a breach is a defect | Rule book `texts.why` |
| `{{EFFECT}}` | What the defect does to the test | Rule book `texts.effect` |
| `{{FIX}}` | How to correct it | Rule book `texts.fix` |
| `{{REVIEW_SUMMARY}}` | Fragment 2.12 | L2 verdict records |
| `{{QUOTE_LINES}}` | Fragment 2.4 | Rule book quotes + quote checker |
| `{{TC_ID}}` | Test case ID of the worked example | `test_cases.jsonl` |
| `{{TC_DISPLAY_ID}}` | Display ID of that test case; `-` when the record has none | `test_cases.jsonl` |
| `{{POLARITY}}` | `positive` or `negative`, as declared | `test_cases.jsonl` |
| `{{TC_NAME}}` | Test case name | `test_cases.jsonl` |
| `{{TC_DESIGN}}` | Fragment 2.9 | `test_cases.jsonl` |
| `{{FILES}}` | Fragment 2.8 | Test case record + L0 inventory |
| `{{STEP_FIELD_DUMPS}}` | Fragment 2.5 | Test data files, findings store, coverage ledger |
| `{{K}}` | Step number of the worked example's finding | Finding `step` |
| `{{SEGMENT}}`, `{{FIELD}}` | Segment and field (element) of the finding | Finding + normalized model |
| `{{ACTUAL}}` | Value at the pointer, re-read from the file (3.4) | The file |
| `{{EXPECTED}}` | Expected value or relation | Finding `expected` |
| `{{CORRECTION}}` | Fragment 2.10 | Rule check |
| `{{FILE}}`, `{{FILE_LINK}}` | File holding the finding, and its link | Finding `file` |
| `{{JSON_POINTER}}` | RFC 6901 pointer to the value | Finding `json_pointer` |
| `{{PDF_PAGE}}` | PDF page of the rule's first quote; inside a quote line, the page of that quote | Rule book quotes |

### 4.3 Quote line and footer

| Placeholder | Meaning | Source |
|---|---|---|
| `{{SECTION}}` | 2026-5 section number and title where the quote is | Quote `section` |
| `{{PRINTED_PAGE}}` | Printed page label of the quote's page | Quote `printed_page` |
| `{{VERBATIM_QUOTE}}` | The quote, character for character | Quote `text` |
| `{{PDF_LINK}}` | Relative link to the 2026-5 PDF | Run configuration |
| `{{MATCH_MODE}}` | `nosup`, `loose` or `spans next page`; omitted for `exact` | Quote checker |
| `{{ENGINE}}`, `{{ENGINE_VERSION}}` | Engine name and version | Run record |
| `{{RULEBOOK_VERSION}}`, `{{RULEBOOK_SHA}}` | Rule-book version and SHA-256 | Run record |
| `{{RUN_ID}}` | ID of this run | Run record |
| `{{TIMESTAMP}}` | Render time, ISO 8601 with offset | Renderer |

### 4.4 Fragment placeholders

| Placeholder | Meaning | Fragment |
|---|---|---|
| `{{TYPE_LABEL}}` | `Test data defect`, `Test design defect` or `BR / scenario defect` | 2.2 |
| `{{TYPE_HIGH}}`, `{{TYPE_MED}}`, `{{TYPE_LOW}}`, `{{TYPE_TOTAL}}` | Defects of that type by severity, and in total | 2.2 |
| `{{TYPE_TC}}`, `{{TYPE_TD}}` | Distinct test cases / test data files affected by defects of that type | 2.2 |
| `{{STEP_ROLE}}` | Declared role of the step's leg | 2.5, 2.7 |
| `{{MESSAGE_KIND}}` | Request layout of the step, as identified by the engine | 2.5, 2.7 |
| `{{SEGMENT_LINES}}` | The segment lines of one step | 2.5 |
| `{{VALUE}}` | A request value, copied from the file (3.4) | 2.5 |
| `{{SIGN}}` | Sign after a value | 2.5 |
| `{{FIRST_TC}}`, `{{LAST_TC}}` | First and last ID of a range | 2.6 |
| `{{COUNT}}` | Number of affected steps in a group | 2.7 |
| `{{LINE}}` | Line number of a record in `test_cases.jsonl` or a CSV | 2.8, 3.6-3.8 |
| `{{TC_LINK}}` | Link to that line | 2.8 |
| `{{TEST_TYPE}}` | Declared test type | 2.9 |
| `{{N_STEPS}}` | Number of steps | 2.9 |
| `{{LEG_CHAIN}}`, `{{ROLE}}`, `{{TX_CODE}}` | Declared legs: role and transaction code of each | 2.9 |
| `{{ENTRY_MODE}}` | Declared entry mode | 2.9 |
| `{{NEG_TARGET}}`, `{{TARGET}}` | Declared negative target | 2.9 |
| `{{DIMENSIONS}}` | Declared dimensions of the test case | 2.9 |
| `{{CORRECTED_VALUE}}` | The single correct value | 2.10 |
| `{{ALLOWED_VALUES}}` | The allowed values | 2.10 |
| `{{FORMAT_DESCRIPTOR}}` | Allowed length, character set and structure | 2.10 |
| `{{FAMILY}}`, `{{SUBJECT}}` | Rule family code; segment and field (or record and member) | 2.11 |
| `{{N_DEF_CLUSTERS}}`, `{{N_DEF_EXAMPLES}}` | Clusters of the defect; examples opened in L2 | 2.12 |
| `{{ORIGIN}}` | Where the rule came from | 2.12 |
| `{{L0_FILES}}`, `{{L0_PARSED}}` | In-scope files hashed / parsed | 2.13 |
| `{{L1_EVALUATIONS}}`, `{{L1_FINDINGS}}` | Rule evaluations (rule × artifact) / findings recorded | 2.13 |
| `{{L2_CONFIRMED}}`, `{{L2_REJECTED}}` | Clusters confirmed / rejected and removed | 2.13 |
| `{{L3_SINGLE}}` | Single-member classes | 2.13 |
| `{{L3_CANDIDATES}}`, `{{L3_RULES}}` | L3 candidates / rules approved from them | 2.13 |
| `{{L4_RECORDS}}`, `{{L4_CANDIDATES}}`, `{{L4_RULES}}` | Full records explored / candidates / rules approved | 2.13 |
| `{{L5_RESULT}}` | L5 outcome | 2.13 |
| `{{STAGES_NOT_EXECUTED}}` | `none`, or the stages that did not run | 2.13 |
| `{{NOTES_METRICS}}` | Metrics from imported verification notes | 2.13 |
| `{{N_NOTES_FILES}}`, `{{NOTES_RUN_ID}}` | Notes files imported / the run they refer to | 2.13 |
| `{{PRECISION}}`, `{{WILSON_LOW}}`, `{{WILSON_HIGH}}`, `{{N_JUDGED}}` | Precision, its 95% Wilson interval, and the number of Agree + Disagree verdicts | 2.13 |
| `{{N_MISSES}}`, `{{MISS_RULE_IDS}}` | Misses reported / rules created from them | 2.13 |
| `{{N_DISAGREE}}`, `{{N_DISAGREE_CLOSED}}` | Disagree verdicts / those analysed and closed | 2.13 |
| `{{PREV_RUN_ID}}` | ID of the previous run | 2.14 |
| `{{N_NEW}}`, `{{N_STILL}}`, `{{N_FIXED}}` | Defects by diff state | 2.14 |
| `{{I_NEW}}`, `{{I_STILL}}`, `{{I_FIXED}}` | Instances by diff state | 2.14 |
| `{{NEW_IDS}}`, `{{STILL_IDS}}`, `{{FIXED_IDS}}` | Defect IDs by diff state | 2.14 |
| `{{G1}}`, `{{G2}}`, `{{G3}}`, `{{G4}}`, `{{G5}}`, `{{G6}}`, `{{G7}}`, `{{G8}}`, `{{G9}}` | Gate status | 2.15 |
| `{{MAX_INLINE}}` | Longest list written inline before `<details>` is used | 2.18 |
| `{{ARTIFACT}}`, `{{REASON}}` | A coverage exception and its reason | 2.18 |
| `{{MAX_VALUE_CHARS}}` | Longest value shown in full in a step dump | 3.4 |
| `{{MEMBER_PATH}}` | Parent member of the JSON pointer | 3.7, 3.8 |
| `{{REC_COUNT}}`, `{{REC_KIND}}`, `{{REC_RANGES}}` | Affected BR / scenario records, their kind, their IDs | 3.8 |
| `{{EX_REC}}`, `{{REC_ID}}`, `{{REC_NAME}}`, `{{REC_SUMMARY}}` | Worked-example record: ID, name, summary of its declared content | 3.8 |
| `{{COLUMN}}` | Column name of a CSV location | 3.8 |
