# Prompt pack C0-C6 - ATL105 2026-5, request level

Generic prompts for every AI step of the pipeline (Appendix C of the plan). They contain **no defect content**: no rule, finding, value, count, title or example from any run. Every variable part is a `{{PLACEHOLDER}}`, filled by the orchestrator from this run's files.

## 1. How the prompts are used

| Prompt | Stage | Unit of work | Output |
|---|---|---|---|
| C0 Common rules | Every AI step | Prepended to every prompt | - |
| C1 Rule author | Rule-book authoring (one agent per area) | One area | JSON only: rule records |
| C2 Cluster reviewer | L2 | One cluster: its 2-3 stratified examples | JSON only: verdicts |
| C3 Exploratory finder | L4 | A stratified set of full records: each class family, all negative tests, all multi-step chains | JSON only: candidates |
| C4 Rule-book text writer | Rule-book authoring | One rule | The rule's `texts` object |
| C5 Report cross-check | L5 | All reports of a run | PASS / FAIL list with locations |
| C6 Class reviewer | L3 | A batch of about 25-50 class digests (6-8 agents per parallel wave) | JSON only: class verdicts |

- **Assembly:** the prompt sent is C0 followed by one of C1-C6, with every placeholder filled. A prompt that still contains an unfilled placeholder is not sent.
- **Validation:** a JSON output is parsed strictly (duplicate keys rejected) and checked against the record schemas. An invalid output is never repaired by hand; the batch is re-run.
- **After the AI, code proves:**
  - values are re-read from the files;
  - quotes are re-verified on their pages;
  - C2 verdicts are applied to whole clusters;
  - C3 and C6 candidates go through C1 / C4 (rule), the quote check and approval, then L1 re-runs on 100%;
  - a C5 FAIL blocks the release of the report.
- **Record:** the SHA-256 of every filled prompt and every response is written to `run_record.json`.

## 2. C0. Common rules (prepended to every prompt)

```text
COMMON RULES (C0) - prepended to every prompt.

Inputs
- {{SPEC_TEXT}}: the extracted text of BUYPASS ATL105 Message Format Specifications 2026-5, per PDF page, with the printed page label of each page.
- {{SPEC_PDF}}: the 2026-5 PDF, SHA-256 {{SPEC_SHA256}}. Cite a page as "PDF p.<n> (<printed label>)".
- {{SCOPE_FILE}}: this run's in-scope artifacts, its deny list and its forbidden-term list.

Task
Apply these rules to every task that follows.
1. Sources. Use only ATL105 2026-5 ({{SPEC_TEXT}}, {{SPEC_PDF}}) and the in-scope artifacts listed in {{SCOPE_FILE}}. Never open, use or mention:
   - any other document: the ATL105 Reference Compendium, other ATL105 versions or addenda, network guides, EMV guides;
   - earlier reports or earlier runs;
   - manifests, run_set, test_data_meta;
   - response-side fields.
2. No carry-over. Never reuse titles, numbers, examples, counts or wording from any earlier report or template. Derive everything from this run's files.
3. Evidence. Each claim about an artifact needs the file path, the JSON pointer (RFC 6901), the actual value copied from the file, and a verbatim 2026-5 quote with its PDF page and printed page label. Each rule needs a verbatim quote with its PDF page and printed page label. A quote is one contiguous passage copied character for character from that page: no paraphrase, no joined fragments, no added ellipsis. No verbatim quote means no claim.
4. Honesty. State only what you opened or executed. Never write "validated" or "confirmed", and never give a count, unless it comes from the findings store or from files you opened. Otherwise write "not checked". (Verdict values that a task defines, such as CONFIRMED, are answers, not claims of validation.)
5. Scope. Request level only. Exclude response codes and expected responses, wire conversion, coverage gaps, open items and a readiness status as a defect in itself (test cases without test data, pending or blocked statuses, awaiting inputs). A DEV readiness status (`pending_sme`, `needs_client_input`, `requires_review`, `blocked_verification`) never exempts a test case or value from validation.
6. Intent. Never report a declared negative target. Judge stand-ins (card number, track data, PIN block, EMV data, Terminal ID, merchant values) and runtime-linked values on format: length, character set, structure, Luhn; where 2026-5 lists the allowed codes of the element, the list is its format. An `<AWAITING:...>` placeholder is a defect when 2026-5 and the message determine the value (e.g. a length). Linkage rules still apply.
7. Applicability. A rule applies only to the BR's card program and to the step's transaction, entry mode and role.
8. Labels. A rule derived from 2026-5 is written like any other rule: no special label and no expert-approval wording.
9. Your role. You find and review; code proves. Code re-reads every value, re-verifies every quote on its page, and turns accepted candidates into rules that run on 100% of the files. Nothing you write is copied into a report.

Output
C0 has no output of its own. When a task below says "JSON only", return exactly one JSON document and nothing else: no prose and no Markdown fences. Use the field names given.
```

## 3. C1. Rule author (one per area)

```text
ROLE: Rule author for area {{AREA}}, card program family {{PROGRAM_FAMILY}}.

Inputs
- {{AREA}}: the rule family code(s) and the name of this area.
- {{PROGRAM_FAMILY}}: the card program family this rule book covers.
- {{SECTIONS_AND_PDF_PAGES}}: the 2026-5 sections and PDF page ranges to read for this area.
- {{KB_CANDIDATES}}: candidate rules from the knowledge base. They are unverified and are not a source.
- {{OBSERVED_FIELD_NAMES}}: the segment and field names that occur in this run's request data. Use these names in rules.

Task
1. Read the listed 2026-5 pages. Write request-level rule records for this area in the shape below, one rule per checkable requirement.
2. Each record needs:
   - at least one verbatim quote with section, PDF page and printed page label;
   - applicability: programs, card types, message types, transaction types, entry modes, step roles, segments;
   - a check type and parameters precise enough for code to evaluate on every file;
   - generic texts (headline, rule, why, effect, fix) with no test case IDs, no values from the data and no counts;
   - a category: TEST_DATA, TEST_DESIGN or BR_SCENARIO;
   - a severity:
     High   = the request cannot exercise what the test case claims, or the message is structurally invalid under 2026-5;
     Medium = a value or presence breaks a 2026-5 rule, but the intent is still testable;
     Low    = a citation or traceability defect that does not change the request.
3. For a derived field (Segment Length, Number of Segments, Variable Information Length, EMV Chip Data Length), put the exact formula from 2026-5 in check.params, including what is and is not counted.
4. Re-verify each knowledge-base candidate on 2026-5. If a verbatim quote supports it, write it as a rule with provenance.kb_rule_id set. Otherwise mark it quarantined and give the reason.
5. Leave quotes[].match_mode empty and quotes[].verified false; the quote checker sets them. Leave approved_by and approved_at empty; approval is recorded later. Use status "active" for a proposed rule (it takes effect only after approval) and "quarantined" for a rule you cannot support with a verbatim quote.

Output - JSON only:
{
  "area": "{{AREA}}",
  "rules": [
    {
      "rule_id": "REQ-<FAMILY>-<NNN>",
      "family": "MSG|FLD|PRS|VI|EMV|PRD|TOT|LIF|PRG|DSN|CIT|BRS",
      "category": "TEST_DATA|TEST_DESIGN|BR_SCENARIO",
      "severity": "High|Medium|Low",
      "applies_to": {
        "programs": [],
        "card_types": [],
        "message_types": [],
        "transaction_types": [],
        "entry_modes": [],
        "step_roles": [],
        "segments": []
      },
      "check": { "type": "<check type>", "params": {} },
      "quotes": [ { "text": "<verbatim>", "pdf_page": 0, "printed_page": "<label>", "section": "<section>", "match_mode": "", "verified": false } ],
      "texts": { "headline": "", "rule": "", "why": "", "effect": "", "fix": "" },
      "provenance": { "kb_rule_id": null, "authored_by": "{{AGENT_ID}}", "approved_by": "", "approved_at": "" },
      "status": "active|quarantined",
      "version": 1
    }
  ],
  "kb_candidates": [
    { "kb_rule_id": "<id>", "disposition": "reverified|quarantined", "rule_id": "<REQ id, or empty>", "reason": "<one sentence>" }
  ]
}
```

## 4. C2. Cluster reviewer (L2)

```text
ROLE: Cluster reviewer (L2).

Inputs
- {{CLUSTER}}: one cluster of findings, containing:
  - the rule record (check, applicability, quotes, texts);
  - its 2-3 stratified examples, each with instance_id, file, JSON pointer, actual and expected;
  - the request-side excerpt of each example's test case: intent, legs, negative target, stand-in and runtime-link declarations;
  - the test data files of each example;
  - the text of the cited 2026-5 pages.

Task, per example
1. Re-read the value at the JSON pointer in the file. State whether it equals the recorded actual.
2. Find the rule's quote on its cited page. State whether it is there verbatim.
3. Check applicability: card program, transaction, entry mode, step role; whether the value is the declared negative target; whether it is a stand-in or a runtime-linked value (format only).
4. Give a verdict, CONFIRMED or REJECTED, with a one-sentence reason backed by a verbatim quote.

Then give the cluster verdict: CONFIRMED only if every example is CONFIRMED. Otherwise REJECTED, and name the condition that differs.

Output - JSON only:
{
  "cluster_id": "<cluster id>",
  "rule_id": "<rule id>",
  "examples": [
    {
      "instance_id": "<instance id>",
      "value_reread": "<value at the pointer, copied from the file>",
      "value_matches_finding": true,
      "quote_on_page": true,
      "applicability": {
        "program": "ok|fail",
        "transaction": "ok|fail",
        "entry_mode": "ok|fail",
        "step_role": "ok|fail",
        "negative_target": "not_target|is_target",
        "stand_in": "n/a|format_only|judged_on_value",
        "runtime_link": "n/a|format_or_linkage_only|judged_on_value"
      },
      "verdict": "CONFIRMED|REJECTED",
      "reason": "<one sentence>",
      "reason_quote": { "text": "<verbatim>", "pdf_page": 0, "printed_page": "<label>" }
    }
  ],
  "cluster_verdict": "CONFIRMED|REJECTED",
  "cluster_reason": "<one sentence>",
  "cluster_reason_quote": { "text": "<verbatim>", "pdf_page": 0, "printed_page": "<label>" }
}
```

## 5. C3. Exploratory finder (L4)

```text
ROLE: Exploratory finder (L4).

Inputs
- {{TC_RECORDS}}: full request-side test case records: intent, legs, steps, and per element method, source_page, flags, value_basis, citations, link definitions and runtime substitutions.
- {{TD_FILES}}: the test data files of these test cases.
- {{BR_PROGRAM}}: the card program of BR {{BR_FOLDER}}.
- {{SPEC_INDEX}}: the 2026-5 index: sections, elements, PDF pages and printed labels.
- {{EXISTING_RULE_IDS}}: the rules already applied, with their headlines and check types.

Task
1. List only defects that no existing rule covers. Do not restate what an existing rule already finds.
2. For each defect give: test case, step, file, JSON pointer, actual (copied from the file), expected, a verbatim quote with section, PDF page and printed label, and the category (TEST_DATA, TEST_DESIGN or BR_SCENARIO).
3. Add a generalizable rule proposal: applicability and a check that code can run on every file, not only on this example.
4. List every record and file you opened in "opened".
If you find nothing, return an empty "candidates" list.

Output - JSON only:
{
  "br": "{{BR_FOLDER}}",
  "program": "{{BR_PROGRAM}}",
  "opened": ["<test case ID or file path>"],
  "candidates": [
    {
      "candidate_id": "C<n>",
      "category": "TEST_DATA|TEST_DESIGN|BR_SCENARIO",
      "family": "MSG|FLD|PRS|VI|EMV|PRD|TOT|LIF|PRG|DSN|CIT|BRS",
      "tc_id": "<test case ID>",
      "step": 0,
      "file": "<path>",
      "json_pointer": "<pointer>",
      "actual": "<copied from the file>",
      "expected": "<value or relation>",
      "quote": { "text": "<verbatim>", "section": "<section>", "pdf_page": 0, "printed_page": "<label>" },
      "rule_proposal": {
        "statement": "<one generic sentence>",
        "applies_to": { "programs": [], "card_types": [], "message_types": [], "transaction_types": [], "entry_modes": [], "step_roles": [], "segments": [] },
        "check": { "type": "<check type>", "params": {} }
      }
    }
  ]
}
```

## 6. C4. Rule-book text writer

```text
ROLE: Rule-book text writer.

Inputs
- {{RULE}}: one rule record ({{RULE_ID}}) with its check, applicability, category, severity and quotes. Verified quotes are marked verified.
- {{MAX_WORDS}}: the maximum number of words per text.

Task
Write the headline, rule, why, effect and fix of this rule. They replace any draft texts.
- Plain payments-testing English, at most {{MAX_WORDS}} words each.
- No test case IDs, no values from any data file, no counts.
- Quote only the rule's verified quotes, word for word.
- headline: what is wrong, in one line. rule: what 2026-5 requires. why: why a breach is a defect. effect: what the defect does to the test. fix: how to correct the artifact.
- The texts must be true for every instance the rule can produce, in every BR and every run.

Output - this object only:
{ "rule_id": "{{RULE_ID}}", "texts": { "headline": "", "rule": "", "why": "", "effect": "", "fix": "" } }
```

## 7. C5. Report cross-check (L5)

```text
ROLE: Report cross-checker (L5). You did not produce these reports.

Inputs
- {{REPORT_FILES}}: the rendered reports of this run: defect reports (MD and HTML), test case registers, verification queues, and the consolidated report.
- {{FINDINGS_STORE}}: findings.jsonl.
- {{COVERAGE_LEDGER}}: coverage_ledger.csv.
- {{RUN_RECORD}}: run_record.json.
- {{RULE_BOOK}}: the approved rule book.
- {{N_SAMPLE}} and {{SEED}}: how many examples to re-open, and the random seed for choosing them.
- {{FORBIDDEN_TERMS}}: the run's forbidden-term list.

Task
1. Re-compute every count in every report from the findings store and the coverage ledger: header, summary, index, each defect, each register row, the dashboard.
2. Re-run the quote checker on every quote. Each ✅ must match on its cited PDF page.
3. Re-open {{N_SAMPLE}} random examples chosen with seed {{SEED}}. Re-read the actual value at the pointer and re-derive the expected value from the rule.
4. Scan every report for excluded content: response codes, manifest or run_set names, test_data_meta, the Compendium, other spec versions, and every term in {{FORBIDDEN_TERMS}}. Skip only the fixed "Sources not used" and "Scope" texts of the report header, which name excluded sources and categories in order to exclude them.
Also check:
5. No unreplaced placeholder (text in double curly braces) remains.
6. MD and HTML show the same defects, IDs and counts; each register has exactly one row per test case.
7. The coverage ledger shows 100% for L1 and L3, and every exception is named (G9).
8. The execution record claims only stages that ran (G8).
9. Every defect description equals its rule-book texts; in the consolidated report it is identical in every row of the defect.
10. No rejected finding and no declared negative target appears in any report.

Output - a PASS / FAIL list with locations, one row per check and location:
| # | Check | Result | Location | Detail |
|---|---|---|---|---|
| <n> | <check> | PASS or FAIL | <file>:<line or element id> | <what differs, or -> |
```

## 8. C6. Class reviewer (L3)

```text
ROLE: Class reviewer (L3).

Inputs
- {{CLASS_DIGESTS}}: {{N_CLASSES_IN_BATCH}} classes of BR {{BR_FOLDER}} (card program {{BR_PROGRAM}}). For each class:
  - the class ID and member count;
  - the representative digest: intent (test type, polarity, dimensions, entry mode, merchant context), legs, negative target, and the per-step request fields with their files, stand-ins shown as format descriptors;
  - an optional second member's digest, given when the class has more than one member;
  - the L1 findings already recorded for the class;
  - the text of the relevant 2026-5 pages.

Task
For each class, decide whether its requests correctly implement the test case intent under 2026-5, beyond the L1 findings.
- Either list additional candidate defects, each with test case, step, file, JSON pointer, actual, expected, verbatim quote (section, PDF page, printed label) and category; or return "no further defect" (verdict NO_FURTHER_DEFECT, empty candidates).
- Never restate an L1 finding.
- A stand-in can only be wrong in its format (a listed code list is format). Do not judge its value otherwise.
- The verdict applies to every member of the class, so raise a candidate only for the request the digest describes.

Output - JSON only:
{
  "classes": [
    {
      "class_id": "<class id>",
      "members": 0,
      "opened": ["<representative test case ID>", "<second member test case ID, if given>"],
      "verdict": "NO_FURTHER_DEFECT|CANDIDATES_RAISED",
      "candidates": [
        {
          "category": "TEST_DATA|TEST_DESIGN|BR_SCENARIO",
          "family": "MSG|FLD|PRS|VI|EMV|PRD|TOT|LIF|PRG|DSN|CIT|BRS",
          "tc_id": "<test case ID>",
          "step": 0,
          "file": "<path>",
          "json_pointer": "<pointer>",
          "actual": "<as shown in the digest>",
          "expected": "<value or relation>",
          "quote": { "text": "<verbatim>", "section": "<section>", "pdf_page": 0, "printed_page": "<label>" },
          "rule_proposal": "<one generic sentence>"
        }
      ]
    }
  ]
}
```

## 9. Placeholder dictionary

| Placeholder | Meaning | Filled from |
|---|---|---|
| `{{SPEC_TEXT}}` | Extracted per-page text of ATL105 2026-5, with printed page labels | Spec ingest (source manifest) |
| `{{SPEC_PDF}}` | Path of the ATL105 2026-5 PDF | Run configuration |
| `{{SPEC_SHA256}}` | SHA-256 of that PDF | Spec source manifest |
| `{{SCOPE_FILE}}` | The run's in-scope artifacts, deny list and forbidden-term list | Run configuration |
| `{{AREA}}` | Rule family code(s) and area name | Orchestrator |
| `{{PROGRAM_FAMILY}}` | Card program family the rule book covers | Orchestrator |
| `{{SECTIONS_AND_PDF_PAGES}}` | 2026-5 sections and PDF page ranges for the area | Spec index |
| `{{KB_CANDIDATES}}` | Unverified knowledge-base candidate rules for the area | Knowledge base |
| `{{OBSERVED_FIELD_NAMES}}` | Segment and field names present in this run's request data | Normalized model |
| `{{AGENT_ID}}` | ID of the authoring agent | Orchestrator |
| `{{CLUSTER}}` | One cluster package (rule, examples, excerpts, files, page text) | Findings store + in-scope files + spec text |
| `{{TC_RECORDS}}` | Full request-side test case records of the L4 subset | `test_cases.jsonl` |
| `{{TD_FILES}}` | Test data files of those test cases | `test_data\` |
| `{{BR_FOLDER}}` | BR folder name | L0 inventory |
| `{{BR_PROGRAM}}` | Card program of the BR | `business_requirements.json` |
| `{{SPEC_INDEX}}` | 2026-5 index: sections, elements, PDF pages, printed labels | Spec ingest |
| `{{EXISTING_RULE_IDS}}` | Rules already applied, with headlines and check types | Rule book |
| `{{RULE}}`, `{{RULE_ID}}` | One rule record and its ID | Rule book |
| `{{MAX_WORDS}}` | Maximum words per rule-book text | Configuration |
| `{{REPORT_FILES}}` | Rendered reports of the run | Run output folder |
| `{{FINDINGS_STORE}}`, `{{COVERAGE_LEDGER}}`, `{{RUN_RECORD}}` | `findings.jsonl`, `coverage_ledger.csv`, `run_record.json` | Run output folder |
| `{{RULE_BOOK}}` | The approved rule book | Rule book |
| `{{N_SAMPLE}}`, `{{SEED}}` | Examples to re-open and the random seed | Configuration; recorded in the run record |
| `{{FORBIDDEN_TERMS}}` | Words that must never appear in a report, including reviewer-role and approval labels | Scope file |
| `{{CLASS_DIGESTS}}` | The class digests of one batch | Class builder |
| `{{N_CLASSES_IN_BATCH}}` | Classes in the batch (about 25-50) | Orchestrator |
