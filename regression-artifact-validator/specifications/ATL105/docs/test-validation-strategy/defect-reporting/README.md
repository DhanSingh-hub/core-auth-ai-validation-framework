# ATL105 2026-5 request-level defect reporting - documentation set

Generic templates, layout specifications and prompts for the pipeline that finds and reports **request-level** defects in a delivery (BR, scenarios, test cases and test data) against the **BUYPASS ATL105 Message Format Specifications 2026-5**.

> **Placeholders only.** Every variable part in this folder is a `{{PLACEHOLDER}}`. Nothing here is the result of a run. The folder contains no real test case IDs, BR names, file names, values, counts or defect titles, and none may be added.

> **Binding standard for every full run:** [ATL105_Full_Run_Validation_Prompt.md](../../../../../ATL105_Full_Run_Validation_Prompt.md) - the chat prompt that triggers a run, the standard procedure, the defect format standard and the acceptance checklist. Where a document in this folder differs from it (test case register, verification queue, verification notes, dashboards, Agree / Disagree controls), the standard and the sheets the framework generates prevail.

## 1. Purpose

- **One fixed format** for everything a run writes: the per-BR defect report (MD + HTML), the consolidated defect report, the test case register, the verification queue and the verification notes.
- **One fixed prompt pack**, so every AI step gets the same rules, inputs and output shape in every run.
- **One vocabulary** (severity, defect categories, signs, glossary) and **one manual verification procedure**.

## 2. Principle: AI finds; code proves

| Who | Does | Does not |
|---|---|---|
| Code | Runs every approved rule on 100% of the in-scope files (L1). Records every finding with file, JSON pointer, actual, expected and rule. Re-reads values, re-computes counts, verifies every quote on its 2026-5 page. Renders every report. | Print a value it did not read, a count it did not compute or a quote it did not verify. |
| AI reviewers | Confirm or reject finding clusters (L2). Review every test case through its class (L3). Explore full records for new rule types (L4). Cross-check every report (L5). | Write facts into a report. An AI finding is never reported directly. |
| Tester | Validates independently (L6) and exports Agree / Disagree / Unsure notes. | Carry any part of the coverage: automated coverage is 100% without L6. |

- Anything an AI proposes becomes a **rule**: verbatim 2026-5 quote → mechanical quote check → approval → L1 re-run on 100% of the files. Only code-produced findings reach a report.
- Every value, count and quote in a report is re-computed or machine-verified from this run's files and the 2026-5 text.
- Defect wording (headline, rule, why, effect, fix) is stored **once per rule** in the approved rule book. The same defect reads identically in every BR and every run, and the AI cannot re-invent a defect.

## 3. No carry-over and the placeholder convention

- **No carry-over rule.** No run, report, template or prompt reuses titles, numbers, examples, counts or wording from any earlier report or earlier run. Everything is derived from this run's in-scope files, this run's findings store, coverage ledger and run record, and the approved rule book. Earlier reports and earlier runs are never inputs; they are kept as they are.
- **Syntax:** `{{UPPER_SNAKE_CASE}}`. Each template lists every placeholder with its meaning and its source.
- **Fragments:** some placeholders stand for generated rows, lists or lines. Each template defines the exact fragment format.
- **No leftovers:** a rendered output never contains `{{` or `}}`. An unreplaced placeholder fails the L5 cross-check (G7).
- **Stages that did not run:** a value whose producing stage did not run is rendered as `not run`, never estimated (G8).
- **Examples:** where this folder needs an example, it uses a descriptor in angle brackets (`<tc_id>`, `<count>`) instead of a value.

## 4. Scope

### 4.1 Rule source

- **ATL105 2026-5 is the only rule source:** BUYPASS ATL105 Message Format Specifications 2026-5 (`{{SPEC_PDF}}`, SHA-256 `{{SPEC_SHA256}}`), used through its extracted per-page text and the quote checker.
- **Explicitly excluded sources** (never opened, used or cited as a basis): the ATL105 Reference Compendium; any other ATL105 version; any ATL105 addendum; network guides; EMV guides; any other document; earlier reports and earlier runs.
- A request value whose **only** basis is a non-ATL105 document is itself a test design defect. The other document is never consulted to decide what the right value is.

### 4.2 Level

Request level only: what each test data file sends, and how the test case, scenario and BR describe that request. Response-side fields are never used.

### 4.3 In-scope artifacts (per BR)

| Artifact | Files validated |
|---|---|
| BR | `business_requirements.json` |
| Scenarios | `business_scenarios.json`, `scenario_supporting_rules.json`, `follow_on_leg_combinations.csv` |
| Test cases | `test_cases.jsonl` |
| Test data | `test_data\*.json` |

The JSON and JSONL files are the source of truth. Markdown, CSV and XLSX renderings of them are not validated. `follow_on_leg_combinations.csv` is a source in its own right and is validated.

### 4.4 Never opened, never a defect source

- **Packaging:** `MANIFEST.json`, `build_manifest.json`, `run_set.json`, `DELIVERY_CONTRACT.md`, and the folders `coverage\`, `reports\` and `test_data_meta\`.
- **Coverage, open-item, readiness and self-report files:** `validation_report.json`, `open_pair_questions.*`, `excluded_combinations.csv`, `coverage_report.json`, `test_case_validation.json`, `test_case_skips.json`, `capability_sources.json`, `rule_evidence_sources.json`, `client_flow_coverage.*`.
- **Sources:** everything listed as excluded in 4.1.

### 4.5 Out of scope (never reported)

- Response codes and expected responses.
- Wire conversion by the Provo converter.
- Coverage gaps.
- Open items.
- Execution readiness as a defect in itself, including test cases without test data, pending or blocked statuses, and awaiting
  inputs. The test cases and values that carry such a DEV status (`pending_sme`, `needs_client_input`, `requires_review`,
  `blocked_verification`) are validated like all others and their defects are reported (binding since 2026-12-13).

### 4.6 Scope decisions every rule follows

| Topic | Decision |
|---|---|
| Derived fields | Segment Length, Number of Segments, Variable Information Length and EMV Chip Data Length must be correct in the JSON. A mismatch is a defect. |
| Stand-ins | Card number, track data, PIN block, EMV data, Terminal ID and merchant values are judged on format: length, character set, structure, Luhn. Where 2026-5 lists the allowed codes of an element (e.g. EMVYES / EMVNOT, Card Label), the list is its format. |
| Awaiting-input placeholders | An `<AWAITING:...>` placeholder is a defect when 2026-5 and the message determine the value (e.g. a length from its data). Only a placeholder whose value can come from the client alone is listed under "Not defects". |
| Runtime-linked values | Values the test case declares as filled at execution (`flow_response_runtime_value`, `link_defs`, `runtime_substitutions`) are judged on format only. The linkage rules themselves are checked. A relation between amounts (e.g. product total vs Segment 100 amounts) is still reported when the runtime-linked values provably cancel out: each declares its response source, the values of one source are identical and appear on both sides (value kind `runtime_cancelled`). |
| Negative tests | The declared negative target is never reported. Isolation (only the target is broken) is checked. |
| Spec-implied rules | Reported like any other defect: no special label and no expert-approval wording. |
| Rejected false positives | Omitted from every report. |
| Unparseable test data file | A test data defect, and a named coverage exception. |
| Formats | Markdown + HTML. |

## 5. Defect categories

| Category | Definition |
|---|---|
| **Test data defect** | The request in a test data file breaks a 2026-5 rule: message structure, segments, field format, presence, derived fields, segment contents or values carried between steps. An unparseable test data file is a test data defect. |
| **Test design defect** | Test case intent, flow, negative-test design, card program, a wrong or non-verbatim ATL105 citation, or a request value whose *only* basis is a non-ATL105 document. |
| **BR / scenario defect** | A BR or scenario statement that contradicts 2026-5. |

Severity (High / Medium / Low), rule families, signs and the full glossary: [severity-and-glossary.md](severity-and-glossary.md).

## 6. Coverage layers L0-L6

```text
L0 Intake: allow-list, strict JSON, SHA-256 of every input, inventory counts
L1 Deterministic rules: 100% of TD files, steps, test cases, scenarios and the BR
L2 AI cluster review: 100% of finding clusters (verdict applies to every instance in the cluster)
L3 AI class review: 100% of test cases through request-signature equivalence classes
L4 AI exploratory deep-dive: discovers new rule types -> quote check -> approval -> L1 re-run on 100%
L5 Independent cross-check: 100% of reports
L6 Manual validation: independent; feeds back -> rule fixes -> full re-run -> diff
```

| Layer | What it does | Coverage | Prompt / output |
|---|---|---|---|
| **L0 Intake** | Allow-list of in-scope files, strict JSON with duplicate-key rejection, SHA-256 of every input, inventory counts. | Every in-scope file | `run_record.json` |
| **L1 Deterministic rules** | Every applicable approved rule on every TD file, step, test case, scenario and the BR. Every instance is recorded: file, JSON pointer, actual, expected, rule. | 100% | `findings.jsonl`, `coverage_ledger.csv` |
| **L2 AI cluster review** | Findings are grouped into clusters (rule × BR × failure pattern). Code proves each cluster is homogeneous (same rule, same expected relation, same step-role family) or splits it. A reviewer opens 2-3 stratified examples and returns CONFIRMED or REJECTED; the verdict covers every instance in the cluster. Rejected clusters are removed and their rule is fixed. | 100% of clusters | C2 |
| **L3 AI class review** | Code computes a request signature for every test case; identical signatures form a class. A reviewer reads the representative (plus one random member when the class has more than one) with the relevant 2026-5 pages, and lists defects L1 did not find or returns "no further defect". The verdict applies to every member; a unique signature is reviewed on its own. BRs and scenarios get the same class review. | 100% of test cases, through classes | C6 |
| **L4 AI exploratory deep-dive** | Reads full records (citations, `value_basis`, links) for each class family, all negative tests and all multi-step chains, to discover rule types that digests cannot show. | Stratified subset | C3 |
| **L5 Independent cross-check** | Re-computes counts, re-verifies quotes, re-opens sample examples and scans for excluded content. | 100% of reports | C5 |
| **L6 Manual validation** | An independent check on top: the pilot sample, then the 10k approach. Verdicts feed back: rule fixes → full re-run → diff. | Independent sample | [manual-verification-guide.md](manual-verification-guide.md) |

- An AI candidate from L3 or L4 is never reported directly. It becomes a rule (C1, C4), its quote is verified, the rule is approved, and L1 re-runs on 100%.
- The **coverage ledger** records, for every test case, TD file, scenario and BR, which layers covered it and the result. Its totals are printed in every report, and every exception is named.

## 7. Gates G1-G9

Every reported defect passes all nine gates.

| Gate | Requirement |
|---|---|
| **G1 Source** | A verbatim quote, verified on the cited 2026-5 PDF page. No other document. |
| **G2 Scope** | Request level, in-scope artifact, not an excluded category. |
| **G3 Program-aware** | Applies to the BR's card program and to the step's transaction, entry mode and role. |
| **G4 Intent-aware** | Not a declared negative target. A DEV readiness status (`pending_sme`, `needs_client_input`, ...) never exempts. Stand-ins and runtime links judged on format (a listed code list is format); a placeholder is reported when the message determines its value. |
| **G5 Deterministic** | Produced by L1 on 100% of files. Values re-read from files; counts from the findings store. |
| **G6 AI-confirmed** | Its cluster was reviewed in L2. Rejected findings are removed. |
| **G7 Cross-checked** | L5 re-computes counts, re-verifies quotes, re-opens sample examples and scans for excluded content. |
| **G8 Honest execution record** | What ran, versions, hashes and counts. No claim about a stage that did not run. |
| **G9 Coverage** | The ledger shows 100% for L1 and L3. Every exception is named. |

## 8. Files in this folder and how they fit together

| File | Defines | Used by |
|---|---|---|
| `README.md` | This overview: principle, scope, layers, gates, output layout | Everyone |
| [defect-report-template.md](defect-report-template.md) | Per-BR defect report in the 5-column format, generated fragments, rendering rules, placeholder dictionary | MD renderer, L5 |
| [consolidated-defect-report-template.md](consolidated-defect-report-template.md) | Consolidated report: one row per affected BR in each defect table, continuous S.No, cross-BR dashboard | MD renderer, L5 |
| [test-case-register-template.md](test-case-register-template.md) | One row for every test case: result, class and AI class verdict, TD files, check-by-hand pointers (not used in the standard full run since 2026-12-13) | Reference only |
| [html-report-layout.md](html-report-layout.md) | The offline HTML report: header, dashboard, filters, defect view, test case view, verification and export, print | HTML renderer, testers |
| [verification-notes-format.md](verification-notes-format.md) | The exact notes file the HTML exports and the next run imports; how the notes are used (not used in the standard full run since 2026-12-13) | Reference only |
| [prompt-pack.md](prompt-pack.md) | Prompts C0-C6 with inputs, task and output | AI agents: rule authoring, L2, L3, L4, L5 |
| [severity-and-glossary.md](severity-and-glossary.md) | Severity, defect categories, rule families, signs, glossary | Rule book, all templates, testers |
| [manual-verification-guide.md](manual-verification-guide.md) | Validating a test case in minutes, pilot exit criterion, the 10k approach, feedback (its Agree / Disagree export is not used in the standard full run since 2026-12-13) | Testers |

```text
ATL105 2026-5 text
   └─► C1 rule author ─► C4 rule-book texts ─► RULEBOOK-REVIEW (approval) ─► approved rule book
                                                                                  │
in-scope files ─► L0 intake ─► L1 rules on 100% ◄─────────────────────────────────┘
                                   │
                                   ├─► findings.jsonl · coverage_ledger.csv · run_record.json
                                   ├─► L2 cluster review (C2): REJECTED ─► rule fixed ─► L1 re-run
                                   ├─► L3 class review (C6) ──┐
                                   └─► L4 exploration (C3) ───┴─► candidate ─► rule (C1, C4) ─► quote check ─► approval ─► L1 re-run on 100%
                                   │
                                   ▼
renderers: defect-report-template.md · consolidated-defect-report-template.md · test-case-register-template.md · html-report-layout.md
                                   │
                                   ▼
L5 cross-check (C5) ─► reports released with their gate status
                                   │
                                   ▼
L6 tester: manual-verification-guide.md ─► verdicts in the HTML ─► notes .md (verification-notes-format.md)
                                   │
                                   ▼
next run: import ─► analyse every Disagree ─► fix rule or class verdict ─► 100% re-run ─► diff
```

`severity-and-glossary.md` supplies the shared vocabulary to every step.

## 9. Run output folder layout

Binding since 2026-12-13 (tester's decision): the defect sheets contain **defects only** - no Agree / Disagree, no verification
controls, no test-case register. Every worked example writes the **complete test data** of the example test case inline, with the
actual value marked ❌ and the value ATL105 2026-5 requires in a ✅ comment on the same line.

```text
regression-artifact-validator\test-output\{{DELIVERY}}_{{YYYY-MM-DD}}\     one dated folder per validation run
├── {{BR_FOLDER}}\
│   ├── Defect_Report.md          per-BR defect sheet (tester's 5-column format)
│   ├── Defect_Report.html        same content, static offline HTML (highlighted test data)
│   ├── data\                     findings, suppressed, rejected, clusters, classes, ledger, run record, cross-check
│   └── runs\{{RUN_ID}}\findings.jsonl   snapshot used for New / Still present / Fixed on the next run
├── Consolidated_Defect_Report.md / .html   all BRs: each defect once, with its affected BRs and test cases;
│                                          "Defects per BR" shows how the unique defects add up to the per-BR sheets
├── complete_Defect_Report.md / .html       every per-BR sheet in one document, BR1 to the last BR (verbatim copies)
├── total_Consildated_BR_Defect.md / .html  optional (`total` command): an earlier Consolidated_Defect_Report's defects copied
│                                          verbatim, then the further defects of a re-run with the extended rule book
├── RULEBOOK-REVIEW.md / .html             every rule, verified quotes, exact check semantics, open questions
├── Pending_Review.md + pending_clusters.json   failure patterns without a review decision (NOT in any sheet)
├── Run_Summary.md + run_summary.json      per-BR counts, defect IDs and cross-check status
└── SEALED.json                            written by `seal` once the run is delivered; no command writes into the folder again
```

Review decisions are persistent: `scripts\atl105_request_validation\rulebook\review_decisions.json` (rule, failure-pattern regex,
programs, CONFIRMED / REJECTED, reason). Only CONFIRMED patterns reach a sheet; patterns without a decision wait in
`Pending_Review.md`. The repeatable run is the prompt `.github\prompts\atl105-defect-report.prompt.md` (see section 11).

## 10. Rules every rendered output follows

1. Counts come from the findings store, the coverage ledger and the run record. Values are re-read from the files. A quote carries ✅ only when the quote checker matched it on the cited page in this run.
2. Defect wording comes from the approved rule book only. No free AI text appears in a report.
3. The MD and HTML versions show the same defects, IDs and counts.
4. Stable IDs (rule, defect, instance, cluster, class) make runs comparable. Every report shows New / Still present / Fixed against the previous run, or states that there is no previous run.
5. Excluded content never appears: response codes and expected responses, manifest or `run_set` names, `test_data_meta`, excluded sources, other spec versions, coverage gaps of the delivery, open items, readiness statements, or any term on the run's forbidden-term list. The only exceptions are the fixed "Sources not used" and "Scope" texts of the report header, which name excluded sources and categories in order to exclude them, and the "DEV status of the test cases" row and per-defect line, which show the DEV readiness codes (`pending_sme`, `needs_client_input`, ...) of the validated test cases.
6. Links are relative. PDF links open the cited page (`#page=N`).
7. The gate status and the execution record are printed exactly as recorded in `run_record.json`.

## 11. Repeatable run (prompt)

Run the VS Code prompt **`/atl105-defect-report`** (`.github/prompts/atl105-defect-report.prompt.md`). It runs the deterministic
pipeline on 100% of the delivery, reviews every pending failure pattern with prompt C2 and records the decisions in
`review_decisions.json`, re-renders the sheets and the consolidated sheet, and checks them (C5). Because rules, wording and review
decisions are stored in the framework, every run produces the same defects for the same delivery.
