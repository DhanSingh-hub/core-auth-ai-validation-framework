# ATL105 knowledge base and guard-railed run validation

Memory, grounding and training-data pipeline for validating the AI team's ATL105 deliveries (business requirements,
scenarios, test cases and test data) against **BUYPASS ATL105 v2026-5**, in the layout of
[MasterCard_Credit_Defect_Demo_Sheet.md](../Dhan_Singh_run_set_20-11_output/MasterCard_Credit_Defect_Demo_Sheet.md).

## Validate a new run from Copilot Chat

Paste into Copilot Chat (change `RUN_FOLDER`):

```text
Follow #file:core-auth-ai-validation-framework/regression-artifact-validator/knowledge_base/prompts/ATL105_VALIDATION_PROMPT.md exactly. RUN_FOLDER=core-auth-ai-validation-framework/regression-artifact-validator/run_set_24_11_mastercard
```

Or type `/validate-atl105` followed by the run folder: it is the agent skill
[.github/skills/validate-atl105/SKILL.md](../../.github/skills/validate-atl105/SKILL.md) of this repository (Copilot offers
it when the repository is the workspace folder or the working directory).

Every new run is validated against **ATL105 2026-5**, the release pinned in
[atl105-spec-version.json](../specifications/ATL105/docs/specs/atl105-spec-version.json): the run validator reads its text and
refuses another release, and the knowledge base stores and cites only its PDF. Check the pin with
`python scripts/atl105_spec_version.py`.

The fixed prompt ([ATL105_VALIDATION_PROMPT.md](prompts/ATL105_VALIDATION_PROMPT.md)) has 17 guardrails (G-01 … G-17) and
six steps:

1. Verify the knowledge base.
2. `validate-run`: the deterministic validation, the defect sheet(s) and their easy-read version(s).
3. Read the sheet and the worklist.
4. Bounded AI review, recorded with `add-finding`.
5. `finalize`.
6. A fixed-format reply.

## The easy-read sheet (manual validation)

Next to every defect sheet, `validate-run` writes `<sheet>_Easy_Read.md` (for example
`MasterCard_Credit_Defect_Sheet_Easy_Read.md`), and `finalize` rewrites it with the AI review. It is written for readers
without deep payment knowledge:

- It lists **only defects** - what the AI team must correct. One card per defect (defect group and validator rule), with
  **one example test case**: test case id, scenario and name, its test data files, **where** the issue is (file, line and
  field), the **actual** and **expected** value, **what** is wrong in plain words, the AI review verdict, and the actual /
  expected test data lines.
- **Check it by hand:** the page of the ATL105 2026-5 PDF (the page number the PDF viewer shows, with the printed page)
  with the exact sentence, the page that defines the element / segment / table, and the compendium rules and pages.
  Sentences are placed on a page only where they are found word for word; check-citations verifies every page and quote.
- The other test cases with the same defect are listed by name only.
- Points to confirm with BUYPASS / SME, values awaited from the client or at run time, and findings the AI review
  rejected are not listed - only counted at the end; they stay in the technical sheet. A verdict moves only the test cases
  it was recorded for: test cases nobody reviewed stay listed as defects, with a note that gives the verdict and its reason.

The details it shows (where / actual / expected / test data lines / ATL105 text) are computed by the validator and stored
with each finding (`finding.detail`). For a run recorded before that, `easy-sheet` re-validates the run folder once and
stores them, matched by finding id.

## What is stored

| Part | Content | Source / rebuild |
|---|---|---|
| Specification | All 294 compendium pages word for word with full-text search. Also 438 sections (42 segments with 295 parsed fields, 232 elements, 123 Appendix I/K tables, code appendices, change notes) and the 847 rules with their spec pages and v2026-5 status (96 new, 14 updated, 2 retired). Plus 560 code values and 65 ambiguity flags. | `ATL105_Reference_Compendium.pdf` → `build` |
| ATL105 PDF | Every page of the ATL105 Message Format Specifications release pinned in `atl105-spec-version.json` (2026-5, 730 pages) with its printed page, and the page that defines each element, segment and Appendix I table - for the page numbers of the easy-read sheet and `spec-find`. Retired releases are not stored. | the pinned PDF in `specifications/ATL105/docs/specs/` → `build` |
| Validation knowledge | The 47 defect kinds of the validator plus I-11 / I-12 (declared stand-ins), each linked to the compendium rules that ground it ([defect_rule_map.json](defect_rule_map.json)), and the 17 guardrails of the prompt | built with the specification |
| History (the memory) | Every validated run, test case and finding (with where / actual / expected / test data lines); every AI / SME review result; every BA / SME decision | the tracked ledger in [history/](history/) |
| Text exports | [source/ATL105_Reference_Compendium_v2026-5.txt](source/ATL105_Reference_Compendium_v2026-5.txt) (`--- PAGE N ---` markers) and [source/atl105_rules_v2026-5.jsonl](source/atl105_rules_v2026-5.jsonl) | written by `build` |

`atl105_knowledge.db` (SQLite) and the training data in `training/` are local and not committed. `build` recreates the
database from the PDFs and reloads every
run, review and decision from `history/`, so committing `history/` keeps the memory for everyone.

### Verification on every build

`build` refuses to replace the database unless all of the following hold:

- All 294 pages have text, and every page belongs to a section.
- Each rule family has its exact count (SEG 254, ELEM-A 127, ELEM-B 141, VARINFO 197, ADDINFO 63, CODE 65), numbered
  without gaps.
- The change notes match: 96 new, 14 updated, and exactly VARINFO-RULE-063 / 160 retired.
- Every rule id mentioned anywhere in the PDF is parsed, and every rule's page citation is exact.
- Segment 100 has its 17 fields, and the only undescribed element numbers are the documented gaps.
- Every code value (Appendix C, E, F, G, H, J, Q) is found on the compendium page recorded for it.
- Every rule id in the curated defect map exists and is not retired.
- Each ATL105 PDF has all its pages, its page footers name its release, at least 200 elements, 35 segments and 75
  Appendix I tables are located, every located definition is on its page, and the PDF has not changed since the build.

## Commands

Run from `regression-artifact-validator`:

| Command | Purpose |
|---|---|
| `python knowledge_base/atl105_kb.py build` / `verify` / `stats` | build and check the knowledge base |
| `... rule SEG-RULE-012 VARINFO-RULE-044` | rule text word for word, with compendium and spec pages; unknown ids are reported as not citable |
| `... rules --segment 153 --status new` | rules by family, status, segment, element, table, appendix or spec page |
| `... search "partial approval indicator"` | full-text search over rules, sections and pages |
| `... segment 100`, `element 121`, `table I-049`, `code J-PAN 10`, `page 38` | structured lookups |
| `... changes`, `flags`, `defects`, `guardrails` | v2026-5 changes, spec ambiguity flags, defect kinds and their basis, guardrails |
| `... validate-run --run <folder> [--out <folder>] [--label 24-11]` | validate a run (set) and write the sheet(s), worklist and records |
| `... validate-run --run <folder> --record-only` | add an earlier run to the history without writing sheets |
| `... add-finding ...` / `add-decision ...` | record AI / SME review results and decisions (citations enforced; `--quote-page N` for compendium section text, `--spec-page N` for a sentence of the ATL105 2026-5 PDF the compendium does not cover, `--supersedes <id>` to correct a result, `--rule <validator rule>` to label one finding when a test case has several of the same defect id, `--also-tcs <ids>` to record the same checked result for more test cases) |
| `... finalize --run-key <key>` | put the review into the sheet(s) and the easy-read sheet(s), check citations, export training data |
| `... easy-sheet --run-key <key>` | (re)write the easy-read sheet(s) of a run set |
| `... spec-find "<text>"`, `spec-find --element 12 --segment 100 --table 005` | the ATL105 2026-5 PDF page of a sentence, element, segment or table |
| `... check-citations <file.md>` | fail on invented / retired rule ids, wrong compendium pages, quotes not in the rule, ATL105 PDF pages that do not exist or quotes not on them |
| `... history [--run-key latest] [--defect D-16]` | recorded runs and defect trends |
| `... export-training` / `rebuild-history` | training JSONL in `training/`; reload the ledger into the database |

## How a run is validated

1. **Validator.** The existing deterministic ATL105 validator
   ([validate-run-and-build-manual-validation.py](../scripts/validate-run-and-build-manual-validation.py)) checks every
   test case and test data file of the main run and of its `data_element_validation` / `terminal_and_host_operations`
   parts.
2. **Declared stand-ins.** Some runs have a delivery contract that declares run-time links and client values in
   `test_data_meta/*.meta.json` (`valueSubstitutions`). There, a finding of a check that only compares the declared
   stand-in value (with the test case's placeholder or the original step) is reported as **I-11** (runtime link) or
   **I-12** (client value), not as a defect. Every other finding on a declared field stands, with a note: format, presence
   and content checks do not depend on the substituted value, and the contract requires stand-ins to be format-valid. The
   validator's text is kept, and part E of the worklist spot-checks both kinds.
3. **History.** The run, its test cases and its findings are recorded. They go to the ledger first (written atomically),
   then to the database. The sheet's "What changed since …" table, the "Defects the BA logged in earlier runs" table and
   every defect's register note ("also in 20-11 (122 test cases)", "new in this run") come from the recorded history.
   Every part of a run set is compared with the same earlier batch: the `--compare-to` run's, or else the latest other run
   set's.
4. **Sheets.** They are written in the demo-sheet layout. On the 20-11 run they match the original demo sheet section by
   section, apart from the history-derived notes. Two sections are added before the appendix:
   - **ATL105 v2026-5 compendium grounding:** each defect kind's basis rules, quoted word for word, and the new or
     updated v2026-5 rules that touch the segments and tables the run sends.
   - **AI review:** filled by `finalize`.
5. **Worklist.** `ATL105_AI_Review_Worklist.md` bounds the AI review. It covers every part of the run set and names the
   run key to record each result against:
   - **A:** v2026-5 rule changes.
   - **B:** SME points the compendium may answer.
   - **C:** one test case per defect group.
   - **D:** earlier decisions to respect.
   - **E:** declared stand-ins.
6. **Review records.** `add-finding` refuses:
   - rule ids that are not compendium rules (in any spelling) and retired rules;
   - quotes that are not word for word in the cited rule, on the `--quote-page` given for section text, or on the
     `--spec-page` of the ATL105 2026-5 PDF;
   - test cases that are not in the run.

   A wrong result is never edited. Record the corrected one with `--supersedes <result id>`
   (`history --run-key <key>` lists the ids). The earlier result stays in the ledger but is no longer shown, exported or
   used as a label.

## Training data (for fine-tuning an LLM)

`export-training` (also run by `finalize`) writes OpenAI-style chat JSONL to `training/`:

| File | Content |
|---|---|
| `atl105_spec_knowledge.jsonl` | Questions answered from the spec: every rule, element, segment and table, with its source. |
| `atl105_validation_findings.jsonl` | Every finding of every recorded run (validator, AI, SME), labelled with its review status, with the validator's expected value, expected test data lines and ATL105 text when stored; superseded results are left out. |
| `atl105_review_decisions.jsonl` | BA / SME / AI decisions. |
| `manifest.json` | What was exported. |

Nothing is fine-tuned automatically. The knowledge base grounds each validation and accumulates reviewed examples for a
later fine-tuning or evaluation.

## Tests

```powershell
python -m unittest discover -s knowledge_base -p "test_*.py"
```
