# Pending review - failure patterns without an AI review decision

These patterns are NOT in any defect sheet. Review each one against its rule's 2026-5 quotes and the example test data, then add a decision to `scripts/atl105_request_validation/rulebook/review_decisions.json` (rule_id, pattern regex, programs, verdict CONFIRMED/REJECTED, reason) and run `refresh`. If a rule misfires for a program, fix the rule (applies_to or check) instead of rejecting instance by instance.

