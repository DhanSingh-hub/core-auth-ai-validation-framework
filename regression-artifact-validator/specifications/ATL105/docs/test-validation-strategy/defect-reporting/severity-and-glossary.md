# Severity, defect categories, signs and glossary - ATL105 2026-5, request level

The shared vocabulary of the rule book, the reports, the prompts and the manual verification. It contains placeholders and definitions only.

## 1. Severity

| Severity | Definition |
|---|---|
| **High** | The request cannot exercise what the test case claims, or the message is structurally invalid under 2026-5. |
| **Medium** | A value or presence breaks a 2026-5 rule, but the intent is still testable. |
| **Low** | Citation or traceability defects that do not change the request. |

- **Severity belongs to the rule.** It is set when the rule is written (prompt C1), approved with the rule and stored in the rule book. Every instance of a rule has the same severity in every BR and every run; no AI step changes it.
- Severity counts in reports count **defects** (rule-level groups), not instances.

## 2. Defect categories

| Code | Label in reports | Definition |
|---|---|---|
| `TEST_DATA` | **Test data defect** | The request in a test data file (`test_data\*.json`) breaks a 2026-5 rule: message structure, segments, field format, presence, derived fields, segment contents, or values carried between steps. An unparseable test data file is a test data defect. |
| `TEST_DESIGN` | **Test design defect** | Test case intent, flow, negative-test design, card program, a wrong or non-verbatim ATL105 citation, or a request value whose *only* basis is a non-ATL105 document. |
| `BR_SCENARIO` | **BR / scenario defect** | A BR or scenario statement that contradicts 2026-5. |

**Never a defect (out of scope):**
- response codes and expected responses;
- wire conversion by the Provo converter;
- coverage gaps;
- open items;
- execution readiness as a defect in itself, including test cases without test data, pending or blocked statuses, and awaiting inputs (the test cases and values that carry a DEV status such as `pending_sme` or `needs_client_input` are validated like all others);
- the declared negative target of a negative test.

## 3. Rule families

| Code | Family | What its rules check | Usual category |
|---|---|---|---|
| `MSG` | Message structure | Message type vs segments, segment order, Number of Segments, version identifier, Segment Type, Segment Length | Test data |
| `FLD` | Field format | Type, length, character set and domain of each element | Test data |
| `PRS` | Presence | Required, conditional or not allowed, by transaction type, entry mode and step role | Test data |
| `VI` | Variable Information (Segment 111) | Table IDs, Variable Information Length vs data length, table formats and codes, duplicates, empty indicators | Test data |
| `EMV` | EMV data (Segment 130) | Well-formed TLV, lengths in bytes, consistency with related request elements, when the segment is required or not allowed | Test data |
| `PRD` | Product data (Segment 102) | Service level, product code, unit of measure, quantity × price vs amount, merchant fit | Test data |
| `TOT` | Totals (Segment 105) | Totals fields, password, totals date, card label, counts and amounts vs the flow | Test data |
| `LIF` | Lifecycle | Values carried between steps: original sequence number, approval number linkage, truncated track on follow-ups, follow-on entry mode, time-out reversal retries, split tender, amounts | Test data / Test design |
| `PRG` | Card program | Transactions, entry modes, EMV, AVS and manual entry supported for the BR's card program | Test design |
| `DSN` | Test design | Test case intent vs test data, negative isolation, preconditions, duplicate requests, polarity flags, single-leg test cases that declare a previous response | Test design |
| `CIT` | Citations | ATL105 quotes and pages in test cases, BRs and scenarios, verbatim on the cited 2026-5 page; request values whose only basis is a non-ATL105 document | Test design / BR / scenario |
| `BRS` | BR / scenario | Program × transaction × entry-mode claims, flow legs, carry rules, and supporting statements sourced from ATL105, vs 2026-5 | BR / scenario |

## 4. Signs used

| Sign | Meaning |
|---|---|
| ✅ | **Verified.** A quote matched on its cited 2026-5 page in this run, or a value checked by at least one approved rule and found correct, or a gate passed. In the test case register: no defect found. |
| ❌ | **Defect.** Followed by → the expected value and the defect ID. In the test case register: the number of defects. For a gate: failed. |
| 🎯 | **Negative test target.** The element a negative test case declares as wrong on purpose. Never reported. |
| *(stand-in)* | **Stand-in value**, judged on format (a listed code list is format). |
| *(runtime link)* | **Runtime-linked value**, filled at execution; judged on format and linkage only. |
| `(empty)` / `(absent)` | An empty value / a missing member. |
| `not run` | The stage that produces this value did not run (G8). |

## 5. Glossary

### 5.1 Artifacts and request structure

| Term | Definition |
|---|---|
| **BR** (business requirement) | The requirement of one delivered card-program scope, in `business_requirements.json` of its BR folder. One BR folder gives one per-BR report. |
| **Scenario** | A business scenario of the BR in `business_scenarios.json`, with its supporting rules in `scenario_supporting_rules.json` and its follow-on leg combinations in `follow_on_leg_combinations.csv`. |
| **Test case (TC)** | One record (one line) of `test_cases.jsonl`. It declares the intent (dimensions, test type, polarity, negative target, entry mode, merchant context), the legs (`tx_legs`), the steps with their test data files and runtime substitutions, and for each request element its `method`, `source_page`, `flags` and `value_basis`. |
| **Test data (TD) file** | One `test_data\*.json` file: the request that one step sends. |
| **Step / leg** | A **step** is one request of a test case, numbered from 1 in execution order, with its own test data file. A **leg** is the test case's declaration for that step in `tx_legs`: role, transaction code, entry code, link definitions, and whether it requires a prior outcome. A multi-step test case has a **step chain**. |
| **Step role** | The role a leg declares. Rules apply per step role (G3), and clusters are homogeneous per step-role family. |
| **Polarity** | `positive` or `negative`, as declared by the test case. |
| **Message kind** | The request layout a step uses, identified by the engine from the message type and segments. |
| **Derived field** | A field whose value follows from the rest of the request: Segment Length, Number of Segments, Variable Information Length, EMV Chip Data Length. It must be correct in the JSON; a mismatch is a defect. The exact formula is part of the approved rule. |

### 5.2 Values

| Term | Definition |
|---|---|
| **Literal value** | A request value taken as written: not a stand-in, not runtime-linked, not an identifier. Literal values are part of the request signature. |
| **Stand-in value** | A value that stands in for one not fixed for testing: card number, track data, PIN block, EMV data, Terminal ID and merchant values, as declared by the test case (for example `awaiting_client_value` with `provisional_value`, or a `realistic_*` method). Judged on **format**: length, character set, structure, Luhn; where 2026-5 lists the allowed codes of the element (e.g. EMVYES / EMVNOT, Card Label), the list is its format. Shown as *(stand-in)*. L3 digests show a format descriptor instead of the value. |
| **Runtime-linked value** | A value filled at execution from an earlier step or response, as declared by the test case (`flow_response_runtime_value`, `link_defs`, `runtime_substitutions`). Judged on format only; the linkage rules are checked. A relation between amounts is still judged when the runtime-linked values provably cancel out (same declared response source and provisional value on both sides). Shown as *(runtime link)*. |
| **Negative target** | The element a negative test case declares as intentionally wrong. Never reported (G4). Isolation is checked: only the target may be broken. Shown as 🎯. |
| **Value kind** | `literal`, `stand_in` or `runtime_link`, recorded on every finding; `runtime_cancelled` when a check proved that the runtime-linked values of a relation cancel out. |

### 5.3 Rules, findings, clusters, classes, defects

| Term | Definition |
|---|---|
| **Rule** | One checkable request-level requirement of 2026-5. It carries an ID (`REQ-<FAMILY>-<NNN>`), family, category, severity, applicability, check, verbatim quotes, fixed texts (headline, rule, why, effect, fix), provenance, status (`active`, `quarantined`, `retired`) and version. |
| **Rule book** | The approved rules. Only approved, active rules run in L1. A **quarantined** rule has no verified 2026-5 support and is not applied. `RULEBOOK-REVIEW.md/.html` presents the rules for approval. |
| **Finding (instance)** | One rule violation at one location: BR, test case, step, file, JSON pointer, actual, expected, rule, polarity, value kind, cluster and run. |
| **Cluster** | The findings of one rule in one BR with the same failure pattern (rule × BR × failure pattern). Code proves each cluster homogeneous (same rule, same expected relation, same step-role family) or splits it. L2 reviews 2-3 stratified examples, and the verdict covers every instance. |
| **Defect** (rule-level group) | All confirmed findings of one approved rule: within one BR in the per-BR report, and across BRs in the consolidated report (one row per BR). It has one stable defect ID, one category, one severity, the rule book's fixed wording, and one worked example per BR. |
| **Request signature** | Computed by code for every test case from: the step chain, the message type per step, segment presence and the field-presence pattern; every literal value, and Segment 111 table IDs and values; the intent fields (dimensions, test type, polarity, negative target, entry mode, merchant context); and the format properties of stand-ins (length, character set, Luhn, track structure). |
| **Class** | The test cases with an identical request signature. They send the same request apart from identifiers and stand-in values. L3 reviews the **representative**, plus one random **second member** when the class has more than one. The verdict (`NO_FURTHER_DEFECT` or `CANDIDATES_RAISED`) applies to every member. A **single-member class** (unique signature) is reviewed on its own. Identifier rules still run in L1 on every member. |
| **Scenario signature** | Dimensions + spec codes + flows. BRs and scenarios get the same class review as test cases. |
| **Candidate** | A possible defect raised by an AI reviewer (L3, L4) or by a tester's note. It is never reported directly: it becomes a rule, its quote is verified, the rule is approved, and L1 re-runs on 100%. |

### 5.4 Evidence

| Term | Definition |
|---|---|
| **JSON pointer (RFC 6901)** | A string that identifies one value in a JSON document: `/`-separated reference tokens from the root. Inside a token, `~1` stands for `/` and `~0` for `~`. Array elements are addressed by zero-based index, and the empty pointer is the whole document. For `test_cases.jsonl` the pointer is relative to one line's record, so a location is "line N + pointer". A location in a CSV file is line + column. |
| **PDF page vs printed page label** | The **PDF page** is the 1-based physical page index in the PDF file. It is the key of the quote checker and the target of `#page=N` links. The **printed page label** is the page number printed in the page footer (chapter-page or appendix-page form; roman numerals in the front matter). Labels are read from the footer text because the PDF defines no page labels. Labels are not unique, so the PDF page is always the key. Reports write "PDF p.N (x-y)". |
| **Verbatim quote** | One contiguous passage copied character for character from one 2026-5 page (or starting on it and continuing on the next page), with section, PDF page and printed label. |
| **Quote checker** | Code that verifies a quote on its cited page of the extracted 2026-5 text and records its match mode. Only a verified quote gets ✅. A rule without a verified quote is not applied (G1). |

**Quote match modes**

| Mode | Meaning | Shown as |
|---|---|---|
| `exact` | The quote occurs in the page text after whitespace and Unicode normalization. | ✅ |
| `nosup` | The quote matches the page's second text variant, in which superscript characters (such as footnote markers) are removed. | ✅ (nosup) |
| `loose` | The same words in the same order match despite table cells extracted in drawing order or words split in narrow columns. Flagged in the report. | ✅ (loose) |
| `spans next page` | The quote starts on the cited page and continues on the next page. The link opens the cited page. | ✅ (spans next page) |

A quote that matches in none of these modes is not verified.

### 5.5 Pipeline

| Term | Definition |
|---|---|
| **L0 Intake** | Allow-list, strict JSON (duplicate keys rejected), SHA-256 of every input, inventory counts. |
| **L1 Deterministic rules** | Every applicable approved rule on 100% of the test data files, steps, test cases, scenarios and the BR. |
| **L2 AI cluster review** | A verdict on 100% of the finding clusters; it applies to every instance in the cluster. |
| **L3 AI class review** | 100% of test cases reviewed through request-signature classes. |
| **L4 AI exploratory deep-dive** | Full records of a stratified subset, to discover new rule types (then quote check → approval → L1 re-run on 100%). |
| **L5 Independent cross-check** | 100% of reports: counts re-computed, quotes re-verified, sample examples re-opened, excluded content scanned. |
| **L6 Manual validation** | The tester's independent check on top; verdicts feed back into rule fixes, a full re-run and a diff. |
| **Gates G1-G9** | The conditions every reported defect passes: Source, Scope, Program-aware, Intent-aware, Deterministic, AI-confirmed, Cross-checked, Honest execution record, Coverage ([README.md](README.md), section 7). |
| **Findings store** | `findings.jsonl`: every reported finding of the run. Report counts come from it. |
| **Coverage ledger** | `coverage_ledger.csv`: for every test case, test data file, scenario and BR, the layers that covered it, the result and any exception. |
| **Run record / execution record** | `run_record.json` holds the input and spec hashes, the engine and rule-book versions and SHA, per-layer counts, timestamps, the stages not executed, and the imported notes with their metrics. The **execution record** is the report's summary of it ("How the defects were found"). |
| **Seeded mutant** | A copy of a file, kept outside the delivery, with a known defect inserted by a seeded generator. Mutants measure each rule family's detection rate (target: at least 95%). |
| **Precision** | The share of judged reported items (defects and findings) that the tester agrees with. |
| **Miss** | A defect a tester finds that the pipeline did not report, for example in a test case marked ✅ no defect found. Every confirmed miss becomes a rule. |
| **Wilson interval** | The 95% confidence interval printed with precision and agreement rates ([verification-notes-format.md](verification-notes-format.md), section 5). |

### 5.6 Stable IDs and run diff states

| ID | Formed from | Stays the same while |
|---|---|---|
| Rule ID | `REQ-<FAMILY>-<NNN>` | Always; an ID is never reused, even after retirement |
| Defect ID | The rule ID | The rule exists; identical in every BR and every run |
| Instance ID | `sha1(br\|tc\|step\|pointer\|rule)` | The location and the rule exist |
| Cluster ID | Rule × BR × failure pattern | The rule, BR and failure pattern exist |
| Class ID | `sha1(signature)` | The request signature is unchanged |
| Run ID | Assigned once per run | - |

| Diff state | Meaning |
|---|---|
| **New** | Present in this run, absent in the previous run. |
| **Still present** | Present in both runs. |
| **Fixed** | Present in the previous run, absent in this run. The reason is shown: `delivery changed` (the file's hash changed), `rule changed` (the rule's version changed), `rule retired` or `artifact removed`. |

Diff states are computed for defects, for instances and, in the consolidated report, for defect × BR rows.
