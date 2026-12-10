# Agent instructions - core-auth-ai-validation-framework

## ATL105 specification version: 2026-5 only

These rules apply on every branch and in every worktree of this repository, whether or not a request mentions a version.

- **Use only BUYPASS ATL105 Message Format Specifications, Version 2026-5** (November 06, 2026; 730 PDF pages) to validate a
  new AI-team run (business requirements, scenarios, test cases, test data) and for every other ATL105 lookup or citation.
  The release is pinned in
  [atl105-spec-version.json](regression-artifact-validator/specifications/ATL105/docs/specs/atl105-spec-version.json):
  - PDF: `regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf`
    (SHA-256 `660db85a28b4de4cc7fff9288a1e1d45ba7d26967bd436c5d713252535ccd43f`).
  - Text for search: `regression-artifact-validator/specifications/ATL105/docs/specs/atl105_2026-5_extracted.txt`
    (`--- PAGE n ---` starts PDF page n).
  - Check both with `python regression-artifact-validator/scripts/atl105_spec_version.py`; it must print `check: PASSED`.
- **Never read, quote or cite a retired release**: 2026-4 (`..._2026-4.pdf`, `extracted_text_new.txt`), 2026-3
  (`..._2026-3.pdf`, `extracted_text.txt`), 2025-3 or older, wherever a copy is (this repository, Downloads, OneDrive, Teams
  or Copilot chat files, older run and evidence folders).
- **Cite** evidence as "ATL105 2026-5" with the section or element and the PDF page. A page or quote taken from an older
  report, sheet, review or decision must be found again in the 2026-5 text before it is reused. When the run under review was
  generated against or cites an older release (for example `"spec_version": "2026-4"` in
  `requirements_scenarios/business_requirements.json`, or older pages in `spec_basis`), say so.
- **Validate a new run with the knowledge base** (`regression-artifact-validator/knowledge_base`, on Develop): the
  `/validate-atl105` skill, or follow `regression-artifact-validator/knowledge_base/prompts/ATL105_VALIDATION_PROMPT.md`
  exactly with `RUN_FOLDER=<run folder>`. Its run validator (`scripts/validate-run-and-build-manual-validation.py` and the
  validators it runs) reads the pinned release and stops on any other one; the knowledge base stores and cites only the
  pinned PDF.
- **Older tooling is not 2026-5 evidence**: the training and model-building scripts, `scripts/delivery_gates.py` and the
  scripts that reuse its source pin, `scripts/new-format-validation.py`, the Java generators and oracles, and every
  `sourceEvidence` or line number taken from `extracted_text.txt` or `extracted_text_new.txt` are built on 2026-3 or 2026-4.
  Do not use them to validate a new run or as evidence for one.
- **Keep the retired files and tools**: do not delete, move or edit them unless asked.
- This covers the ATL105 Message Format Specifications only. Separate documents (Petroleum Industry Processing
  Specifications, IIN Reference Manual, Dynamic Card Table Addendum, InComm Market Basket Data Format, Conexxus product
  codes, the Fiserv EMV guide, ISO 8583) keep their own versions.
- A newer ATL105 release is adopted by adding its PDF and page-marked text to `specifications/ATL105/docs/specs`, updating
  `atl105-spec-version.json`, rebuilding the knowledge base (`python knowledge_base/atl105_kb.py build`) and running the
  tests - not by editing the tools.
