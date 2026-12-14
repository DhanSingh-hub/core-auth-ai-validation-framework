Coverage reports of a generated build: coverage/ (copied to --out).

  rule_ledger.csv/.json      every knowledge-base rule -> its final state for this BR: tested_host / tested_device /
                             planned_not_composed / composition_gap / sme / data_element / operations /
                             not_applicable / informational / unclaimed, with the test cases that test it; a testable
                             rule that is not exercised carries exactly one named reason_class (sme / merchant_process /
                             cardholder / informational / other_br_kind / not_in_selection; the planner's own gap class
                             moves to gap_reason_class) or none (RULE_UNREASONED)
  constraint_proposal_candidates.json  verified network rules without an executable constraint (proposal re-run input)
  theme_coverage.csv/.md     every theme (source document section): state for this BR, host test cases, device /
                             terminal test cases, and a reason for every active theme without a host test case
  technique_coverage.csv     every technique: templates, test cases (host / device), rules claimed, gaps
  dimension_coverage.json    every registry value (goal G1): covered by a host test case, or why not
  realized_coverage.json     planned vs realized (I5): generated tables / response checks / violations that the
                             composed requests actually carry (verified PASS)
  scenario_coverage.json    every uncovered scenario retains all configured reason_codes and reason texts;
                             reason_code is populated only for one code; an empty array means no recorded skip
  composition_gaps.csv       rules a technique claimed but the composer cannot express (reason class per row)
  sme_queue.csv              rules not generated from: quote not located verbatim / LOW confidence
  unclaimed_rules.csv        testable network rules no technique claimed (must be empty)
  parity_report.md/.csv      every reviewed template (config/transaction_patterns.json) -> reproduced by rule (its
                             cited pages tested with the same transactions) and by shape, or the reason
  theme_duties.csv           every duty (rule x kind / shape x acceptance context): met by which test cases, or why not
  contexts.csv               every acceptance context (industry x attendance): status, bound themes, test cases
  sample_merchants.json      the generated sample merchant of each active context
  payment_completeness.md    card-authorization risk areas matched to this BR's rules (covered / partly / gap / no_rule)
  domain_gap_candidates.csv  checklist areas no KB rule backs (SME questions; never generated)
  spec_judge_sme_queue.json/.csv  items not generated because the spec does not decide them (spec judge D1-D4:
                             unclear / rejected / disputed / not judged), with the page and words
  coverage_matrix.csv        spec-backed cells (allowed flow edges x entry modes, judged request tables) -> test cases
  coverage_summary.json      the acceptance metrics, met / not met (spec_judge: SME queue size + regression counts;
                             exercised_share = exercised / (testable - named exclusions), rule_reason_gate)
  informational_rules.csv    plan v4: every rule not tested and why (route reason / triage / the judge's party quote)
  registry_review.csv        plan v4: table entities with no table id of their own (sub-tables / fragments)
  client_inputs.csv          plan v4: merchant capabilities, test cards and values the package waits for
  story_rejections.csv       plan v4: chains not emitted, re-anchored tests, context pairs / settings only stories carry
A rule counts as tested (exercised) only when a test case has evidence for it (bm_duties.evidence_for: a rule check
tagged with it, its own item set / broken / asserted, a carried link it states, the technique it drives); a test case
that only cites it leaves it `cited_only` (test case field cited_rules).
write_shared() writes a rule ledger for the Data Element / Operations BRs built in the same run.
