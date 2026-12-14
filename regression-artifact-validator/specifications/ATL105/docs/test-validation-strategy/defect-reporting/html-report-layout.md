# HTML defect sheet layout (static)

Binding since 2026-12-13 (tester's decision). The HTML sheet is a **static, self-contained, offline** rendering of exactly the same
content as `Defect_Report.md` / `total_Consildated_BR_Defect.md` / `complete_Defect_Report.md`: no scripts, no buttons, no filters, no Agree / Disagree, no
verification export, no external requests.

1. **Title** and the **Item / Value** header table (run, test cases / test data, specification, not used, scope, how the defects were
   found, result, signs used). Consolidated **Result**: the number of unique defects and the number of BR-level defect entries
   (the sum of the per-BR sheets), with BRs with / without defects and the test cases affected. **DEV status of the test cases**:
   the DEV `status` and `status_reasons` codes (`pending_sme`, `needs_client_input`, ...) of all test cases, which are validated
   whatever their status, and of the test cases with defects.
2. **How to read the example test data** and the numbered **confirmation gates**.
3. **Defect numbers in this sheet**: `#` · defect ID and headline · defect type · severity · test cases · test data files
   (consolidated: scope "Common - k of N BRs" / "Unique - BR").
   Consolidated only - **Defects per BR**: one row per BR sheet with its number of defects and its defect IDs in the order of
   that sheet (Defect 1, 2, ...); the total row equals the sum of the BR sheets and names the number of unique defect IDs.
4. One section per defect: **Defect N: headline**, then the 5-column table **S.No · Test cases / test data included · Defect type ·
   Description · Example test data**.
   - *Test cases*: counts, the DEV status codes of these test cases, the example TC in bold, all TC IDs (ranges) and a collapsible
     list of every TC with its name.
   - *Description*: rule, why, effect, fix, review result and the verbatim 2026-5 quotes with ✅ and an `open PDF` link to `#page=N`.
   - *Example test data*: the worked example's design and the **complete test data JSON of every step** in a dark code block; the
     defective line is highlighted red and carries the green comment `// ❌ ACTUAL "x" → ✅ EXPECTED: y [D-...]`; then **What is
     wrong** (actual, expected, corrected value) and **Check by hand** (file, JSON pointer, PDF page).
   - A collapsible table of **all occurrences**, grouped by JSON pointer, actual and expected, listing every test case (step).
5. **Not defects (recorded, not counted)**: rejected failure patterns with their reason and the suppressed categories (negative-test
   targets, stand-in / runtime-linked values judged on format, awaiting-input placeholders whose value can come from the client alone).
6. Footer: engine, rule-book SHA, run ID, timestamp. Print stylesheet expands collapsible lists.
