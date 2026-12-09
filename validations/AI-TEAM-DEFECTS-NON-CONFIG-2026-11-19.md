# AI Team Defects – Non-Config Findings

**Date:** 2026-11-19  
**Source report:** `AI-TEAM-DEFECT-REPORT_16_11.md`  
**Scope:** Findings that concern test-case composition, transaction flow, expected
results, generated structure, coverage, or traceability—not the correctness of
client-supplied configuration values.

## Scope note

Client-provided values in the test-data configuration are treated as external
inputs. This report does not call those values defects merely because mock data
does not produce a particular issuer response. In particular, issuer-decline
scenarios are excluded unless a separate, configuration-independent test-case
composition issue is identified.

The findings below are filtered from the source report; this document does not
replay the test cases or independently verify the cited counts. For partially
retained issues, only the stated non-config portion is in scope.

## Findings

### N17-01 — Positive test cases do not send the condition they claim to test

The TC objective names a table, segment, or condition, but the request omits it.
This is a test-case composition/coverage mismatch, even when the value itself
must eventually come from client configuration. If that value is not yet
available, the TD should represent the awaited input rather than silently omit
the condition.

**Source-reported scope:** 447 positive TCs. The full source finding is retained
as a composition issue; missing client-provided values themselves are not being
classified as defects here.

### N17-02 — Non-issuer negative test cases do not contain their claimed trigger

Issuer-decline cases are excluded. The remaining reported cases claim a
field-allowance or required/optional-field violation, but their TDs do not show
the claimed violation or conflict with an approved case.

**Filtered source-reported scope:** 56 TCs (44 field-not-allowed, 11 optional
segment omission, and 1 required-field omission pattern); 37 were reported as
ready. These counts are inherited from the source report, not independently
recalculated.

### N17-03 — Original Authorization Only requests carry an Approval Number

An original Authorization Only request should not quote an approval that has
not yet been issued. This is a transaction-composition defect, independent of
the client-configured card values.

### N17-04 — Preauthorized completion is asserted as an invalid transition

The source report identifies completion flows that are expected to be declined
despite the described Authorization Only → completion sequence being a
supported flow. This is an expected-result/transaction-flow issue, not a
client-config value finding.

### N17-05 — Generated structural and placement errors in network TDs

Retain only the structural/placement findings that do not depend on supplied
card or PIN values:

- Incorrectly computed Segment 130 length.
- Segment 130 included for an entry mode where it does not apply.
- A negative carrier contains an additional unintended structural violation.

Do not treat client-supplied PIN blocks, track data, or other configured field
contents as defects in this filtered report.

### N17-06 — Inapplicable card-program segments in MasterCard credit requests

The request composition includes segments belonging to other card programs
(for example, fleet, loyalty, or ECA/TeleCheck) in MasterCard credit flows.
This concerns segment applicability and message composition, not the
correctness of client-supplied values within a segment.

### N17-07 — Expected responses contradict ATL105 response codes or layouts

The source report identifies incorrect response-code expectations, response
segments expected in the wrong message type, and inconsistencies between a
TC's name, objective, and oracle. These are test-oracle/flow issues and do not
depend on client configuration values.

### N17-08 — Scenario context and CVM do not match the request

Retain only the scenario-composition mismatches:

- Offline PIN is asserted for non-EMV entry modes.
- CAT-terminal scenarios are labeled as general-retail/CNP contexts while the
  request represents an unattended terminal.

The MCC-specific missing values and Petroleum terminal/profile values from the
source finding are excluded because they may depend on client configuration.

### N17-11 — Split-tender step 2 does not bind runtime-dependent amounts

The second step must use the runtime remainder from the first step and produce
consistent amount fields and segment lengths. This is a transaction-data
binding/serialization issue, not a judgment about the client-configured card
values.

### N17-13 — Supported ATL105 behaviours have no test coverage

The source report identifies missing coverage for supported behaviours,
including Authorization Only reversal, chip fallback to swipe, positive
preauthorized completion, and specified entry modes. The expired-card case is
excluded here because it may require a client-supplied test-card profile.

### N17-14 — Traceability artifacts do not map correctly

The source report identifies incorrect specification references, migration
mappings to different tests, broken TC names, and an incomplete traceability
matrix. These are documentation and traceability defects, independent of
client-configured transaction values.

## Excluded from this filtered report

- Issuer-decline outcomes that require a client-supplied decline card/profile.
- Findings about the actual contents or validity of client-configured field
  values.
- Client-input placeholders, awaited-input metadata, and input-dependent
  readiness statuses (N17-12 and the input-dependent portion of N17-09).
- Field-value findings in data-element/host-operation packages where the
  alleged defect may be caused by a client-configured value (N17-10).
- Review items that the source report leaves for client, BA, or SME confirmation.
