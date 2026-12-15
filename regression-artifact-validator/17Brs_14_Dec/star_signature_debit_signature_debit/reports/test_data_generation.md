# STAR Signature Debit test-data generation

- Generated 518 request JSON files and 518 provenance sidecars for 304 of 305 existing test cases.
- Original financial legs: Card Type 020; follow-on financial legs: Card Type 011, conditional on the original response Settlement Type (Element 198) being S, as confirmed by the user. This response field is a runtime precondition, not an invented request field. If it does not hold, the follow-on is INCONCLUSIVE. Appendix E pp.520-521 supplies the mapping.
- Totals retain their special Prompt Code 990. Expected responses were not changed.
- Request fidelity: 0 mismatches. Physical-message structural checks: 0 errors. Rule-check failures: 0 cases.
- Raw repository wire validator: 172 findings (137 logical-vs-physical message-name mismatches; 35 sample-library Information Byte entries absent from the RI-003 index). These findings are not suppressed; they are not a clean wire-validator pass.
- Existing pending SME/client inputs remain blocking; generated placeholders are not real client data and no test case was approved.

## Not generated

- TC-041473: TC-041473: required segment 123 rendered zero fields (every field in this segment was omitted or unavailable) — refusing to write a document with no required-segment content

No unrelated package, source code, configuration, or shared build store was changed.

## Final validation

- Metadata/provenance validator: exit 0; 518 documents; no errors or warnings. Global candidates/approved pairing check skipped because those global directories are absent.
- Package release checks: zero contract failures; 504 reported findings (484 QE_SAMPLE_UNGATED and 20 CONF_G7_SME_ROUTED). These remain disclosed, not fixed or suppressed.
- Missing sidecars, placeholder tokens, layout violations, provenance mislabels, and wire duplicates: zero.
- All 518 delivered references resolve. One case remains explicitly blocked, not counted as generated.
