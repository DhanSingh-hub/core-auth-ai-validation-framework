# Manual verification guide - ATL105 2026-5, request level (L6)

> **Since 2026-12-13** (tester's decision) the defect sheets carry defects only: the Agree / Disagree controls, the test case view, the verification queue and the notes export described below are not produced. The sampling approach still applies; manual findings flow back as review decisions or new rules ([ATL105_Full_Run_Validation_Prompt.md](../../../../../ATL105_Full_Run_Validation_Prompt.md), section 4, step 9).

How a tester checks any test case in minutes, what the pilot must reach before the other BRs run, how the 10k validation is drawn at scale, and how verdicts flow back into the pipeline.

## 1. What manual validation is

- **L6 is an independent check on top of 100% automated coverage.** Every test case, test data file, scenario and BR is already covered by L1 (rules) and L3 (AI class review). No test case depends on manual validation to be covered.
- **Verdicts feed back.** Each Disagree is analysed, the rule or class verdict is fixed, the run repeats on 100% of the files, and a diff shows the effect. A miss becomes a new rule for every test case, not only the one where it was found.
- **You decide what to verify.** `Manual_Verification_Queue.md` is only a suggested order. Only the seeded random strands (section 6) give unbiased rates, so test cases you add yourself are counted as "own choice".

## 2. Before you start

- Open the BR's `{{BR_FOLDER}}_Defect_Report.html` in Edge, Chrome or Firefox. It works offline from the run output folder. Keep `{{BR_FOLDER}}_Test_Case_Register.md` and, optionally, `Manual_Verification_Queue.md` at hand.
- Make sure the ATL105 2026-5 PDF is at its linked location: the report links open `#page=N`.
- Enter your name or initials in the **Reviewer** field of the HTML.
- **Judge with ATL105 2026-5 only.** No other document decides what a request value should be.

## 3. Validate one test case in minutes

### 3.1 Find it

- **Register:** search the test case ID (Ctrl+F) in `{{BR_FOLDER}}_Test_Case_Register.md`.
- **HTML:** **Test cases** tab → search box, or open `{{BR_FOLDER}}_Defect_Report.html#tc-{{TC_ID}}`.
- **Read the row:**
  - the result: ✅ no defect found, or ❌ N defect(s);
  - the polarity and, for a negative test, its 🎯 target;
  - the steps and test data files;
  - the class with its AI verdict, size and read mark.

### 3.2 A test case with ❌ findings

For **each finding** (one line in the register, one row in the HTML instance table):

| # | Check | Where |
|---|---|---|
| 1 | The value at the JSON pointer is exactly the reported **actual**, including `(empty)`, `(absent)`, spaces and leading zeros. | File link → JSON pointer (section 3.4) |
| 2 | The **quote** is on the linked page and states the requirement. ✅ means the quote checker matched it on that page in this run; a match mode in brackets (`nosup`, `loose`, `spans next page`) tells you how. | PDF page link |
| 3 | The rule **applies here**: the BR's card program, and the step's transaction, entry mode and role. | Test case line, step role, quote |
| 4 | The value is **not the 🎯 target**. A stand-in or runtime-linked value is judged on format (and linkage) only. | Test case line |
| 5 | The **expected** value and the corrected version follow from the quote. | Report row |

Then give your verdicts:
- **Finding:** Agree / Disagree / Unsure, with a note.
- **Defect** (once per defect card, usually after its worked example): Agree / Disagree / Unsure for the defect as a whole.
- **Test case:** is anything else wrong at the request level that is not listed? Agree if the listed findings are real and complete; otherwise Disagree, noting what is wrong or missing.

### 3.3 A test case with ✅ no defect found

1. **Read the intent:** open the test case line (`test_cases.jsonl`, link `#L{{LINE}}`) and read the test type, polarity, negative target, legs, entry mode and dimensions.
2. **Read every request:** open each test data file in step order. Check the message structure and segments, the required and not-allowed fields, the values and formats, the derived fields, the values carried between steps, and the fit with the intent.
3. **Check the class:** `read: representative`, `read: second member` or `read: single member` means the AI reviewer read this request itself. Otherwise the test case shares the verdict of its class, whose requests are identical apart from identifiers and stand-in values.
4. **Give the test case verdict:**
   - **Agree:** no request-level defect under 2026-5.
   - **Disagree:** a defect is missing. The note gives file, JSON pointer, actual, expected and the 2026-5 page.
   - **Unsure:** you could not decide.

### 3.4 Check a value by hand

- **JSON pointer** (RFC 6901): the keys and array indexes from the root, separated by `/`. Arrays count from 0. In a key, `~1` stands for `/` and `~0` for `~`. For `test_cases.jsonl`, the link opens the test case's line, and the pointer is relative to that line's record.
- **In VS Code:** open the file and follow the pointer with the breadcrumbs or the Outline view.
- **In the HTML:** the worked example's JSON viewer opens the pointer and highlights the value.
- **Optional PowerShell helper** (Windows PowerShell 5.1 compatible). It prints the parsed value at a pointer and reports a missing member as absent. Keys are matched case-sensitively. For the exact characters of a number, look at the raw file. The engine's own resolver remains authoritative.

```powershell
function Resolve-JsonPointer {
    param(
        [Parameter(Mandatory = $true)][string]$JsonText,
        [Parameter(Mandatory = $true)][AllowEmptyString()][string]$Pointer
    )
    $node = ConvertFrom-Json -InputObject $JsonText
    if ($Pointer -eq '') { return ,$node }
    if (-not $Pointer.StartsWith('/')) { throw "A JSON pointer starts with '/': $Pointer" }
    foreach ($raw in $Pointer.Substring(1).Split('/')) {
        $token = $raw.Replace('~1', '/').Replace('~0', '~')
        if ($node -is [System.Array]) {
            if ($token -notmatch '^(0|[1-9][0-9]*)$' -or [int]$token -ge $node.Count) {
                throw "No array element '$token' in $Pointer"
            }
            $node = $node[[int]$token]
        }
        elseif ($node -is [System.Management.Automation.PSCustomObject]) {
            $member = @($node.PSObject.Properties | Where-Object { $_.Name -ceq $token })
            if ($member.Count -eq 0) { throw "No member '$token' in $Pointer (absent)" }
            $node = $member[0].Value
        }
        else {
            throw "Cannot descend below '$token' in $Pointer"
        }
    }
    return ,$node
}

function Show-JsonValue {
    param([AllowNull()]$Value)
    if ($null -eq $Value) { 'null' }
    elseif ($Value -is [string]) { '"{0}"  (string, {1} characters)' -f $Value, $Value.Length }
    else { ConvertTo-Json -InputObject $Value -Depth 20 -Compress }
}

# A test data file
$text = Get-Content -LiteralPath '{{TD_FILE_PATH}}' -Raw -Encoding UTF8
Show-JsonValue (Resolve-JsonPointer -JsonText $text -Pointer '{{JSON_POINTER}}')

# A test case record: line {{LINE}} of test_cases.jsonl
$text = Get-Content -LiteralPath '{{TEST_CASES_JSONL_PATH}}' -TotalCount {{LINE}} -Encoding UTF8 | Select-Object -Last 1
Show-JsonValue (Resolve-JsonPointer -JsonText $text -Pointer '{{JSON_POINTER}}')
```

In a single-quoted PowerShell string, write a `'` inside the path or pointer as `''`.

### 3.5 Write a useful note

- **Disagree:** `{{FILE}} {{JSON_POINTER}}: actual {{ACTUAL}}, expected {{EXPECTED}} per 2026-5 PDF p.{{PDF_PAGE}} - {{REASON}}`
- **Unsure:** what you could not decide, and why.
- **Agree:** a note is optional.
- Never give another document as the basis of a verdict.

### 3.6 Not a defect: do not Disagree for these

- Response codes and expected responses.
- Wire conversion by the Provo converter.
- Coverage gaps and open items.
- Execution readiness as a defect in itself: test cases without test data, pending or blocked statuses, awaiting inputs. (Test cases and values that carry a DEV status such as `pending_sme` or `needs_client_input` are still validated and their defects reported.)
- The declared 🎯 negative target.
- The value of a stand-in beyond its format (a listed code list is format) or of a runtime-linked value (only its format and linkage count).
- Markdown, CSV or XLSX renderings of the JSON files.

**But:** a request value whose *only* basis is a non-ATL105 document **is** a test design defect, and you may Disagree when it was missed.

## 4. Record and export verdicts

- Verdict controls sit on every defect card (`defect`), every instance row (`finding`) and every test case row (`test_case`), including ✅ test cases. Every change is saved automatically in this browser.
- Use **Export my verification notes (.md)** regularly and at the end. Notes live only in this browser profile until exported.
- Put the exported files in `{{NOTES_INBOX}}` for the next run: one file per BR report, plus one for the consolidated report if you used it.
- The file format and the import rules are in [verification-notes-format.md](verification-notes-format.md).

## 5. Pilot exit criterion

The pilot BR is validated, fixed and signed off **before** the pipeline runs on the remaining BRs.

| # | Criterion |
|---|---|
| 1 | **Every defect pattern verified:** every defect in the pilot report has a `defect` verdict, and one L2-reviewed example of every cluster has a `finding` verdict. The queue lists these examples first. |
| 2 | **No-finding sample verified:** a seeded random sample of `{{PILOT_SAMPLE_SIZE}}` test cases with no findings (✅), drawn by code with seed `{{SEED}}` (recorded in `run_record.json`), each has a `test_case` verdict. |
| 3 | **Agreement ≥ 95%:** Agree / (Agree + Disagree) over all verdicts of criteria 1 and 2. It is printed with its 95% Wilson interval, and separately for criteria 1 and 2, so that a weak part stays visible. |
| 4 | **Every Disagree closed:** analysed with a recorded outcome; rule or class fixes approved; re-run on 100%; diff produced. Every Unsure is resolved. |
| 5 | **Sign-off** recorded for the pilot. |

## 6. At scale: the 10k approach

The 10k manual validation is an **independent layer on top of 100% automated coverage**. It measures the pipeline and finds what it missed; it never replaces coverage. The budget is about 10,000 distinct test cases across all BRs.

| Strand | What is drawn | Size | What it measures |
|---|---|---|---|
| **A. Cluster examples** | One L2-reviewed example of every cluster in every BR, starting with each defect's worked example | `{{N_CLUSTER_EXAMPLES}}` (all clusters) | Precision per reported pattern: every pattern is seen by a person |
| **B. Stratified random** | Random test cases, stratified by BR × polarity × single- or multi-step × message kind, with proportional allocation and at least `{{MIN_PER_STRATUM}}` per stratum | ~2,400 | Overall agreement, within ±2 percentage points at 95% confidence whatever the true rate |
| **C. No-finding sample** | Random ✅ test cases, stratified by BR | ~1,000 | Miss rate: if no miss is found, the 95% upper bound is about 0.3% (rule of three: 3 / n) |
| **D. High-risk strata** | Negative tests, multi-step chains, EMV requests, test cases with High-severity findings, single-member classes, classes with candidates raised, rules quoted in loose mode, coverage exceptions | The rest of the 10k budget | Targeted assurance where defects are most likely or most costly |

- **Sample sizes:** n = z² · p(1-p) / E² = 1.96² × 0.25 / 0.02² ≈ 2,401 for ±2 points in the worst case (p = 0.5). Zero events in n draws gives a 95% upper bound of about 3 / n.
- **Seeded and recorded:** code draws every strand with a seed. The seed, the strata and the allocation are recorded in `run_record.json`, so the sample can be reproduced.
- **Overlap:** strands B and C are drawn independently, so each stays a proper random sample. A test case drawn in several strands is verified once, and its verdict counts in each of them. Strand D fills the budget with test cases not drawn yet.
- **Metrics per strand:**
  - B gives the overall agreement rate;
  - C gives the miss rate among ✅ test cases;
  - A gives precision per pattern;
  - D and "own choice" are reported, but not used for the overall rates.
- **Work per BR:** verify in the BR's HTML and export one notes file per BR.
- **Suggested order within a BR:** defect examples first, then each class's representative, then High severity, negative tests, multi-step flows and EMV. The order is only a suggestion; the choice is yours.

## 7. How verdicts feed back

1. You export notes into `{{NOTES_INBOX}}`.
2. The next run imports them and maps every item through the stable IDs ([verification-notes-format.md](verification-notes-format.md)).
3. Each Disagree is analysed against 2026-5. The outcome is one of: rule fixed, rule retired, cluster split, class verdict fixed, new rule (miss), or kept with the supporting quote.
4. Changed rules are approved. The run repeats L0-L5 on **100%** of the files, and the report's "Changes since previous run" shows New / Still present / Fixed.
5. The execution record prints precision with its Wilson interval, the misses with the rules created from them, and how many Disagree verdicts were closed.
6. A miss becomes a rule, so it is fixed for every test case in every BR the rule applies to.
7. The new HTML shows your earlier verdicts read-only. An item whose rule version or values changed is flagged `re-verify`. Unsure items head the next queue.

## 8. `Manual_Verification_Queue.md` layout

Rendered by code into each BR folder (and, across BRs, into `consolidated\`). Placeholders only:

````markdown
# {{BR_FOLDER}} - Manual verification queue (suggested order, optional) - run {{RUN_ID}}

Seed `{{SEED}}` · {{N_QUEUE}} test cases · strands: {{STRAND_COUNTS}} · you decide what to verify; test cases you add yourself count as "own choice".

| # | Strand | Test case | Why selected | Result | Open |
|---|---|---|---|---|---|
| {{Q}} | {{STRANDS}} | {{TC_ID}} | {{WHY_SELECTED}} | {{RESULT}} | [HTML](<{{BR_FOLDER}}_Defect_Report.html#tc-{{TC_ID}}>) · [register](<{{BR_FOLDER}}_Test_Case_Register.md>) |
````

- **Order:** Unsure items from the previous run; defect and cluster examples (strand A); each class's representative; High severity; negative tests; multi-step flows; EMV; then the random strands B and C.
- The consolidated queue adds a BR column after `#`, and its links point into each BR folder.

## 9. Placeholders

| Placeholder | Meaning |
|---|---|
| `{{BR_FOLDER}}`, `{{RUN_ID}}`, `{{TC_ID}}` | BR folder, run ID, test case ID |
| `{{LINE}}` | Line of the test case in `test_cases.jsonl` |
| `{{TD_FILE_PATH}}`, `{{TEST_CASES_JSONL_PATH}}` | Paths of the file to check |
| `{{JSON_POINTER}}` | RFC 6901 pointer from the report |
| `{{FILE}}`, `{{ACTUAL}}`, `{{EXPECTED}}`, `{{PDF_PAGE}}`, `{{REASON}}` | Parts of a Disagree note |
| `{{NOTES_INBOX}}` | Folder from which the next run imports notes (run configuration) |
| `{{PILOT_SAMPLE_SIZE}}` | Size of the pilot's random sample of ✅ test cases |
| `{{SEED}}` | Random seed of a drawn sample, recorded in `run_record.json` |
| `{{N_CLUSTER_EXAMPLES}}` | Number of clusters across all BRs (one example each) |
| `{{MIN_PER_STRATUM}}` | Minimum test cases per stratum in strand B |
| `{{N_QUEUE}}`, `{{STRAND_COUNTS}}` | Test cases in the queue; count per strand |
| `{{Q}}`, `{{STRANDS}}`, `{{WHY_SELECTED}}`, `{{RESULT}}` | Queue row: position, strand(s), the selection reason, `✅ no defect found` or `❌ N defect(s)` |
