# ATL105 2026-5 request-level validation (`atl105_request_validation`)

Validates AI-generated **BRs, scenarios, test cases and test data** (JSON) against the **BUYPASS ATL105 Message Format
Specifications 2026-5 only**, at **request level only**, and writes defect sheets in the test team's format. Principle:
**AI finds and reviews; code proves** - every value, count and quote in a sheet is recomputed from the delivery files or
machine-verified on the cited 2026-5 PDF page.

## Run (Python 3.14, standard library only)

**Specification files:** the ATL105 2026-5 PDF (`specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf`,
SHA-256 pinned in `paths.SPEC_PDF_SHA256`) and its extracted text (`specifications/ATL105/docs/specs/atl105-2026-5/`) are in
the repository. To rebuild the text from the PDF, from `scripts`:
`python -m atl105_request_validation.pdf_extract build --out ..\specifications\ATL105\docs\specs\atl105-2026-5`.

From `regression-artifact-validator`:

```powershell
$py = 'C:\Program Files\Python314\python.exe'; $env:PYTHONIOENCODING = 'utf-8'
& $py scripts\run-atl105-request-validation.py all --all --workers 4          # every BR of Full-run-11_Dec + consolidated sheet
& $py scripts\run-atl105-request-validation.py all --br mastercard_credit      # one BR
& $py scripts\run-atl105-request-validation.py refresh --all                   # after review_decisions.json changed (no rule re-run)
& $py scripts\run-atl105-request-validation.py verify-quotes                   # every rule-book quote on its 2026-5 page
& $py scripts\run-atl105-request-validation.py selftest                        # unit tests + seeded mutants
& $py scripts\run-atl105-request-validation.py compile --output-root <folder>   # complete_Defect_Report.md / .html only
& $py scripts\run-atl105-request-validation.py total --output-root <folder> --ext-root <folder2>
                                       # total_Consildated_BR_Defect.md / .html: <folder>'s consolidated defects + <folder2>'s further ones
& $py scripts\run-atl105-request-validation.py seal --output-root <folder>      # mark a finished run as delivered (SEALED.json)
```

`--delivery <folder>` validates another delivery. The repeatable end-to-end run (including the AI review of new failure patterns)
is the chat prompt in [ATL105_Full_Run_Validation_Prompt.md](../../ATL105_Full_Run_Validation_Prompt.md), which also defines
the standard procedure, the defect format and the acceptance checklist for every full run. The VS Code prompt
`/atl105-defect-report` (`.github/prompts/atl105-defect-report.prompt.md`) runs the same prompt; VS Code tasks
`ATL105 request validation: ...` run the commands.

A finished run is sealed with `seal --output-root <folder>` (only with 0 pending patterns and every cross-check PASS). No
command writes into a sealed folder; when today's folder is sealed, the next run goes to `<delivery>_<date>_run2`.

## How it works

| Step | What runs | Where |
|---|---|---|
| Intake | allow/deny lists, strict JSON (duplicate keys rejected), SHA-256 of every in-scope input | `model.py`, `jsonio.py` |
| Rules | 153 rules (`rulebook/rules_*.json`, each with verified 2026-5 quotes; `rules_extended.json` holds the 30 rules added on 2026-12-13: card-program transaction support, check / MICR, loyalty, WIC, NFC, Track 2 length, Segment 111 tables) on 100% of TD files, TCs, scenarios and the BR; central intent guard (negative-test targets never reported; a DEV readiness status such as `pending_sme` / `needs_client_input` never exempts; stand-ins / runtime links judged on format, a listed code list being format, and an amount relation still reported when runtime-linked values provably cancel out; an `<AWAITING:...>` placeholder is reported when the message determines its value) | `engine.py`, `checks/*.py` |
| Review | every failure pattern (cluster) gets a decision from `rulebook/review_decisions.json` (rule, pattern regex, programs, CONFIRMED / REJECTED, reason); only CONFIRMED patterns reach a sheet; patterns without a decision wait in `Pending_Review.md` | `defects.py`, `review.py` |
| Classes | request-signature classes; members proven identical apart from identifiers / stand-ins | `classes.py` |
| Sheets | per-BR and consolidated defect sheets, MD + static HTML, complete test data inline with ❌ actual / ✅ expected | `sheet.py`, `reportdata.py` |
| Cross-check | recount, quote re-verification, value re-read, ledger 100%, leak scan, inputs unchanged | `crosscheck.py` |

## Inputs and exclusions

In scope: `requirements_scenarios/business_requirements.json`, `business_scenarios.json`, `scenario_supporting_rules.json`,
`follow_on_leg_combinations.csv`, `test_cases/test_cases.jsonl`, `test_data/*.json`. Never opened: `paths.DENYLIST`
(MANIFEST.json, build_manifest.json, run_set.json, DELIVERY_CONTRACT.md, `coverage/`, `reports/`, `test_data_meta/` and the
generator's validation/coverage/readiness files). Never reported: response codes and expected responses, Provo wire conversion,
coverage gaps, open items, a readiness status as a defect in itself. Test cases and values carrying a DEV readiness status
(`pending_sme`, `needs_client_input`, `requires_review`, `blocked_verification`) are validated like all others; every sheet shows
these statuses in its header and on each defect.

## Outputs: `test-output/<delivery>_<YYYY-MM-DD>/`

| File | Content |
|---|---|
| `<br>/Defect_Report.md` / `.html` | the BR's defect sheet (Item/Value header, defect numbers, one 5-column table per defect, not-defects) |
| `Consolidated_Defect_Report.md` / `.html` | all BRs: each defect once with every affected BR and its test cases; "Defects per BR" shows how the unique defects add up to the per-BR sheets |
| `complete_Defect_Report.md` / `.html` | every per-BR sheet in one document, BR1 to the last BR, copied verbatim, with an index linking to each defect |
| `total_Consildated_BR_Defect.md` / `.html` | `total` command only: the folder's `Consolidated_Defect_Report` defects copied verbatim (Defect 1..N), then the further defects of `--ext-root` (Defect N+1..); written only if `--ext-root` reproduces defects 1..N exactly |
| `RULEBOOK-REVIEW.md` / `.html` | every rule: verified quotes, exact check semantics (incl. Segment Length formulas), open questions |
| `Pending_Review.md`, `pending_clusters.json` | failure patterns without a review decision (not in any sheet) |
| `Run_Summary.md`, `run_summary.json` | per-BR counts, defect IDs and cross-check status; BR-level defect entries vs unique defects |
| `SEALED.json` | written by `seal`: the run is delivered; SHA-256 of the run-level reports; no command writes into the folder again |
| `<br>/data/` | findings, suppressed, rejected, clusters, classes (+ proofs), coverage ledger, run record, cross-check |
| `<br>/runs/<run_id>/findings.jsonl` | snapshot for New / Still present / Fixed on the next run |

Record formats: `schemas/records.schema.json`. Documentation set and prompt pack:
`specifications/ATL105/docs/test-validation-strategy/defect-reporting/`.

Full-run-11_Dec (2026-12-13): `test-output/Full-run-11_Dec_2026-12-13/` holds the sheets of the rule book before the 30
extended rules (26 unique defects, `Consolidated_Defect_Report.*` kept unchanged) plus `complete_Defect_Report.*` and
`total_Consildated_BR_Defect.*` (56 unique defects); `test-output/Full-run-11_Dec_2026-12-13_ext/` holds the same delivery
validated with all 153 rules (per-BR sheets with all 56 defects). Both folders are sealed. A fresh standard run of the same
delivery reproduced the `_ext` folder exactly (all 91,389 reported findings, every BR sheet, the consolidated and complete
reports; only run ID and time differ). The delivery, both output folders and the 2026-5 specification files are versioned
and kept byte-exact (root `.gitattributes`); the four `test_cases.jsonl` files over 100 MB are stored with Git LFS.
