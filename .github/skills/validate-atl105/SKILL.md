---
name: validate-atl105
description: Validate a new ATL105 run delivered by the AI team (business requirements, scenarios, test cases, test data) against BUYPASS ATL105 2026-5, the release pinned in this repository, with the ATL105 knowledge base. Use when asked to validate, review or check an AI-team ATL105 run folder.
argument-hint: <run folder> [OUT_FOLDER=<folder>] [LABEL=<label>] [COMPARE_TO=<run key>]
---

# Validate a new AI-team ATL105 run - ATL105 2026-5 only

1. The run is validated against **BUYPASS ATL105 Message Format Specifications, Version 2026-5** only, the release pinned in
   [atl105-spec-version.json](../../../regression-artifact-validator/specifications/ATL105/docs/specs/atl105-spec-version.json).
   Check the pin first, from `regression-artifact-validator`:

   ```powershell
   python scripts/atl105_spec_version.py
   ```

   It must print `check: PASSED`. Stop and report the problem if it does not.
2. Follow [ATL105_VALIDATION_PROMPT.md](../../../regression-artifact-validator/knowledge_base/prompts/ATL105_VALIDATION_PROMPT.md)
   exactly, with `RUN_FOLDER` = the run folder given with the command (ask for it when none was given) and `OUT_FOLDER`,
   `LABEL` and `COMPARE_TO` when they were given.
3. Never read, quote or cite a retired release (2026-4, 2026-3, 2025-3 or older). When the run was generated against or cites
   an older release - for example `"spec_version": "2026-4"` in `requirements_scenarios/business_requirements.json`, or
   older pages in `spec_basis` - say so in the final reply.
