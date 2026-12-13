# Verification notes format - export from the HTML, import by the next run

> **Not part of the standard full run since 2026-12-13** (tester's decision): the defect sheets carry defects only - no Agree / Disagree, no verification controls and no notes export. Kept for reference. Manual findings flow back as review decisions or new rules: [ATL105_Full_Run_Validation_Prompt.md](../../../../../ATL105_Full_Run_Validation_Prompt.md), section 4, step 9.

The HTML report's **Export my verification notes (.md)** button ([html-report-layout.md](html-report-layout.md), section 8) writes the tester's verdicts in the format below. The next run imports these files, analyses every Disagree, fixes the rule or class verdict, re-runs on 100% and produces a diff. This file is the only channel through which manual verdicts reach the pipeline.

## 1. The format (exact)

```markdown
# Verification notes - {{BR_FOLDER}} - run {{RUN_ID}}
- exported_at: {{ISO_TIMESTAMP}}
- reviewer: {{REVIEWER}}
| Kind | ID | Verdict | Note |
|---|---|---|---|
| defect | {{DEFECT_ID}} | Agree | {{NOTE}} |
| finding | {{INSTANCE_ID}} | Disagree | {{NOTE}} |
| test_case | {{TC_ID}} | Agree | {{NOTE}} |
```

| Line | Content |
|---|---|
| 1 | `# Verification notes - ` + BR folder + ` - run ` + run ID. In the consolidated report the BR folder is `consolidated`. |
| 2 | `- exported_at: ` + time of the export, ISO 8601. The HTML writes UTC: `YYYY-MM-DDThh:mm:ss.sssZ`. |
| 3 | `- reviewer: ` + the name or initials entered in the HTML. Line breaks are replaced by spaces. |
| 4-5 | The table header and delimiter, exactly as shown. |
| 6 onwards | One row per item that has a verdict. |

| Column | Allowed values |
|---|---|
| **Kind** | Exactly one of `defect`, `finding`, `test_case`. |
| **ID** | `defect`: the stable defect ID. `finding`: the instance ID. `test_case`: the test case ID. In the consolidated report, `defect` and `test_case` IDs are written `{{BR_FOLDER}}/{{ID}}` (with the BR of the row). Instance IDs are written as they are, because they already include the BR. |
| **Verdict** | Exactly one of `Agree`, `Disagree`, `Unsure`. |
| **Note** | Free text, possibly empty. A pipe inside a note is escaped as `\\|` (section 2, rule 4). |

### 1.1 What a verdict means

| Kind | Agree | Disagree | Unsure |
|---|---|---|---|
| `defect` | The defect is real in this BR: rule, quote and applicability are right. | The defect is wrong, or wrong for this BR. The note says why, with the 2026-5 page. | Could not decide. The note says what is missing. |
| `finding` | This instance is real: the value is as reported and breaks the quoted rule. | This instance is not a defect, for example the declared negative target, a stand-in judged on more than format, or a rule that does not apply to this step. The note says why. | Could not decide. |
| `test_case` | The pipeline's result for this test case is right: its findings are real and complete; for ✅, no request-level defect is present. | The result is wrong: a reported finding is not a defect, or a defect is missing. The note gives file, JSON pointer, actual, expected and the 2026-5 page. | Could not decide. |

## 2. Export rules (HTML)

1. One row per item with a verdict. Items without a verdict are not written.
2. Rows are ordered by Kind (`defect`, `finding`, `test_case`), then by ID ascending.
3. Each cell is written as `| ` + value + ` |` with single spaces. An empty note is an empty cell.
4. In a note, each line break (CR LF, CR or LF) is written `<br>`, then each `|` is written `\|`. Nothing else is escaped; a backslash stays a backslash. IDs never contain `|` or line breaks.
5. No other lines are written: no blank lines and no extra sections.
6. The file is UTF-8 with LF line endings, named `Verification_Notes_{{BR_FOLDER}}_{{RUN_ID}}.md`.

## 3. Import rules (next run)

1. **Encoding:** UTF-8 with or without BOM, LF or CRLF. Blank lines and leading or trailing spaces on a line are ignored.
2. **Title:** line 1 must be the title line; otherwise the whole file is rejected.
3. **Metadata:** `exported_at` and `reviewer` are read. A missing value is reported, and the rows are still imported.
4. **Table:** the header row and the delimiter row (dashes, optional colons) start the table.
5. **Cells:** split on `|`.
   - `\|` is a literal pipe, and a backslash not directly before a pipe is a literal backslash.
   - Each cell is trimmed.
   - In the note, `<br>` (also `<br/>` and `<br />`) becomes a line break.
6. **Rejected rows** are listed with line number and reason; nothing is guessed. A row is rejected when:
   - it does not start and end with an unescaped `|`;
   - it does not have exactly 4 cells;
   - its Kind or Verdict is not an allowed value;
   - its ID is empty;
   - its Kind + ID appears more than once in the file (every copy is rejected).
7. **IDs:** the run ID in the title must be a known run. That run's findings store, class records and test case inventory interpret the IDs, and an ID unknown to that run is rejected.
8. **Several files:**
   - For the same reviewer, BR folder and run, only the file with the latest `exported_at` is used.
   - Files of different reviewers are all used. Per item, the combined verdict is Disagree if any reviewer disagrees (until the analysis closes it), Agree if all agree, and Unsure otherwise.
9. **Import report:** `run_record.json` records the files read, the rows accepted, and every rejected row with its line number and reason.

## 4. How the next run uses the notes

1. **Import** every notes file from `{{NOTES_INBOX}}` (section 3).
2. **Map** the items from the notes' run to the new run through the stable IDs: each one is Still present, Fixed, or (for a test case) re-evaluated.
3. **Analyse every Disagree** against ATL105 2026-5 only. The analysis re-reads the value at the pointer, the quote on its page and the applicability (program, transaction, entry mode, step role, negative target, stand-in, runtime link). Each item gets exactly one recorded outcome:

   | Outcome | What happens |
   |---|---|
   | Rule fixed | The check, its parameters, its applicability or its quote is corrected, re-approved and versioned. |
   | Rule retired | The rule no longer applies. Its defects are reported as Fixed with reason `rule retired`. |
   | Cluster split | A heterogeneous cluster is split. The wrong part disappears through the rule fix. |
   | Class verdict fixed | The L3 class verdict is changed. New candidates go through rule, quote check and approval. |
   | New rule (miss) | The missing defect becomes a rule with a verified 2026-5 quote, is approved, and runs on every test case. |
   | Kept | The 2026-5 quote supports the finding. The analysis cites the quote, and the item is flagged for re-verification. |

4. **Re-run** L0-L5 on 100% of the files with the updated rule book.
5. **Diff** against the previous run: New / Still present / Fixed, each Fixed with its reason, in "Changes since previous run".
6. **Print the metrics** (section 5) in the execution record.
7. **Show previous verdicts** read-only in the new HTML. An item is flagged `re-verify` when its rule version, actual value or expected value changed since the verdict.
8. **Queue Unsure items** at the top of the next `Manual_Verification_Queue.md`.

**Misses become rules.** A defect found in a "no defect" test case becomes a new rule. It is then fixed for every test case the rule applies to, in every BR, not only in the test case where it was found.

## 5. Metrics printed in the next run's execution record

Agree and Disagree are counted after combining reviewers (section 3, rule 8). Unsure verdicts are counted but excluded from every ratio.

| Metric | Definition |
|---|---|
| **Precision** `{{PRECISION}}` | Agree / (Agree + Disagree) over `defect` and `finding` verdicts, with n = `{{N_JUDGED}}` and its 95% Wilson interval `{{WILSON_LOW}}`-`{{WILSON_HIGH}}`. The figures per kind are in `run_record.json`. |
| **Test case agreement** | Agree / (Agree + Disagree) over `test_case` verdicts, separately for ❌ and for ✅ test cases, each with its Wilson interval. |
| **Overall agreement** | Agree / (Agree + Disagree) over all verdicts. The pilot exit criterion uses it ([manual-verification-guide.md](manual-verification-guide.md)). |
| **Misses** `{{N_MISSES}}` | Disagree verdicts whose analysis confirmed a missing defect, including every confirmed Disagree on a ✅ test case. Each becomes a rule; the rule IDs are listed (`{{MISS_RULE_IDS}}`). |
| **Disagree closed** | `{{N_DISAGREE_CLOSED}}` of `{{N_DISAGREE}}` Disagree verdicts analysed with a recorded outcome. |
| **Unsure** | The number of Unsure verdicts, listed for follow-up. |

Per sample strand ([manual-verification-guide.md](manual-verification-guide.md), section 6), the same metrics are also printed separately. Only the seeded random strands give unbiased estimates.

**Wilson score interval (95%, z = 1.96)**, for A agreements out of n = Agree + Disagree verdicts, with p = A / n:

```text
low  = ( p + z²/(2n) - z·√( p(1-p)/n + z²/(4n²) ) ) / ( 1 + z²/n )
high = ( p + z²/(2n) + z·√( p(1-p)/n + z²/(4n²) ) ) / ( 1 + z²/n )
```

## 6. Reference importer (Python 3, standard library)

This code is normative for parsing and escaping. The production importer may add the ID mapping and the analysis workflow, but it must parse exactly like this.

```python
import math
import re

KINDS = ('defect', 'finding', 'test_case')
VERDICTS = ('Agree', 'Disagree', 'Unsure')
TITLE = re.compile(r'^# Verification notes - (?P<br>\S.*?) - run (?P<run>\S+)$')
META = re.compile(r'^- (?P<key>exported_at|reviewer):[ \t]*(?P<value>.*)$')
TABLE_HEAD = re.compile(r'^\|\s*Kind\s*\|\s*ID\s*\|\s*Verdict\s*\|\s*Note\s*\|$')
DELIMITER = re.compile(r'^\|(\s*:?-{3,}:?\s*\|){4}$')
BR_TAG = re.compile(r'<br\s*/?>', re.IGNORECASE)


def escape_cell(text):
    """Export rule: each line break becomes <br>, then each | becomes \\|."""
    return re.sub(r'\r\n|\r|\n', '<br>', text).replace('|', '\\|')


def split_row(line):
    """Split one table row into trimmed cells; a backslash directly before | is an escaped pipe."""
    if not line.startswith('|'):
        raise ValueError('a table row must start with |')
    cells, buf, i = [], [], 1
    while i < len(line):
        if line[i] == '\\' and line[i + 1:i + 2] == '|':
            buf.append('|')
            i += 2
        elif line[i] == '|':
            cells.append(''.join(buf).strip())
            buf = []
            i += 1
        else:
            buf.append(line[i])
            i += 1
    if ''.join(buf).strip():
        raise ValueError('a table row must end with an unescaped |')
    return cells


def parse_notes(text):
    """Return (meta, rows, errors); errors are (line, message), line 0 = whole file."""
    lines = [(n, raw.strip()) for n, raw in enumerate(text.lstrip('\ufeff').splitlines(), 1) if raw.strip()]
    title = TITLE.match(lines[0][1]) if lines else None
    if not title:
        raise ValueError('first line must be "# Verification notes - <br_folder> - run <run_id>"')
    meta = {'br_folder': title.group('br'), 'run_id': title.group('run')}
    rows, errors, state = [], [], 'meta'
    for n, line in lines[1:]:
        if state == 'meta' and META.match(line):
            m = META.match(line)
            meta[m.group('key')] = m.group('value').strip()
        elif state == 'meta' and TABLE_HEAD.match(line):
            state = 'delimiter'
        elif state == 'delimiter' and DELIMITER.match(line):
            state = 'rows'
        elif state == 'rows':
            try:
                cells = split_row(line)
            except ValueError as exc:
                errors.append((n, str(exc)))
                continue
            if len(cells) != 4:
                errors.append((n, 'expected 4 cells, found %d' % len(cells)))
            elif cells[0] not in KINDS:
                errors.append((n, 'unknown Kind %r' % cells[0]))
            elif not cells[1]:
                errors.append((n, 'empty ID'))
            elif cells[2] not in VERDICTS:
                errors.append((n, 'unknown Verdict %r' % cells[2]))
            else:
                rows.append({'line': n, 'kind': cells[0], 'id': cells[1],
                             'verdict': cells[2], 'note': BR_TAG.sub('\n', cells[3])})
        else:
            errors.append((n, 'unexpected line'))
    groups = {}
    for row in rows:
        groups.setdefault((row['kind'], row['id']), []).append(row)
    for (kind, item_id), group in groups.items():
        if len(group) > 1:
            errors.extend((r['line'], 'duplicate %s %s: row ignored' % (kind, item_id)) for r in group)
    rows = [r for r in rows if len(groups[(r['kind'], r['id'])]) == 1]
    for key in ('exported_at', 'reviewer'):
        if not meta.get(key):
            errors.append((0, 'missing ' + key))
    return meta, rows, errors


def wilson(agree, judged, z=1.96):
    """95% Wilson score interval for agree / judged, where judged = Agree + Disagree."""
    if judged == 0:
        return None
    p = agree / judged
    denom = 1 + z * z / judged
    centre = p + z * z / (2 * judged)
    half = z * math.sqrt(p * (1 - p) / judged + z * z / (4 * judged * judged))
    return max(0.0, (centre - half) / denom), min(1.0, (centre + half) / denom)
```

## 7. Placeholders

| Placeholder | Meaning |
|---|---|
| `{{BR_FOLDER}}` | BR folder of the verified report; `consolidated` for the consolidated report |
| `{{RUN_ID}}` | ID of the run whose report was verified |
| `{{ISO_TIMESTAMP}}` | Time of the export, ISO 8601 (UTC from the HTML) |
| `{{REVIEWER}}` | Name or initials of the tester |
| `{{DEFECT_ID}}` | Stable defect ID |
| `{{INSTANCE_ID}}` | Stable instance ID of one finding |
| `{{TC_ID}}` | Test case ID |
| `{{ID}}` | Any of the three IDs above |
| `{{NOTE}}` | The tester's note, escaped as in section 2 |
| `{{NOTES_INBOX}}` | Folder from which the next run imports notes files (run configuration) |
| `{{PRECISION}}`, `{{N_JUDGED}}`, `{{WILSON_LOW}}`, `{{WILSON_HIGH}}` | Precision, the number of Agree + Disagree verdicts behind it, and its 95% Wilson interval |
| `{{N_MISSES}}`, `{{MISS_RULE_IDS}}` | Confirmed misses and the rules created from them |
| `{{N_DISAGREE}}`, `{{N_DISAGREE_CLOSED}}` | Disagree verdicts, and those analysed with a recorded outcome |
