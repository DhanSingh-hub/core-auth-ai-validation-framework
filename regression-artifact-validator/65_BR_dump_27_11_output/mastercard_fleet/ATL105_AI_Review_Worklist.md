# ATL105 AI review worklist - mastercard_fleet

Written 2026-11-30T17:11:02+05:30 by `knowledge_base/atl105_kb.py validate-run`. Work through parts A, B, C and E as step 4 of `knowledge_base/prompts/ATL105_VALIDATION_PROMPT.md` and respect part D. Record each result with `add-finding` against the run key of the part named in the row (it refuses rule ids and quotes that are not in the compendium), then run `finalize` once with the main run run key - it finalizes every part of the run set.

| Part | Short name | Run key |
|---|---|---|
| main run | main | `mastercard_fleet:main:20261130-170734-afc341` |

## A. v2026-5 rule changes that touch this run

For each rule: run `atl105_kb.py rule <id>`, open an example's test data (and its `test_data_meta` sidecar when there is one), and record against the part in 'Record in': COMPLIANT (the requests meet the rule), NEW_DEFECT (the test data breaks it - give --tc), or NEEDS_SME / NOT_IN_COMPENDIUM when the rule does not decide it.

| # | Rule | Status | About | Rule text | Example test cases | Record in |
|---|---|---|---|---|---|---|
| A1 | ELEM-B-RULE-140 | new | segment 102 | Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159 | main: TC-013349, TC-013350, TC-013351 | main |
| A2 | VARINFO-RULE-188 | new | segment 102 | Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81 | main: TC-013349, TC-013350, TC-013351 | main |
| A3 | CODE-RULE-063 | new | segment 111 | Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88 | main: TC-013349, TC-013350, TC-013351 | main |
| A4 | VARINFO-RULE-167 | new | info table I-032 | Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27 | main: TC-013365, TC-013402, TC-013439 | main |
| A5 | VARINFO-RULE-196 | new | info table I-082 | Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88 | main: TC-013367, TC-013405, TC-013441 | main |
| A6 | VARINFO-RULE-197 | new | info table I-082 | Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88 | main: TC-013367, TC-013405, TC-013441 | main |
| A7 | ADDINFO-RULE-046 | updated | info table I-049 | Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26 | main: TC-013383, TC-013419, TC-013422 | main |
| A8 | ADDINFO-RULE-051 | updated | info table I-049 | MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent (updated v2026-5) pK-31 | main: TC-013383, TC-013419, TC-013422 | main |
| A9 | ADDINFO-RULE-058 | new | info table I-049 | Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31 | main: TC-013383, TC-013419, TC-013422 | main |
| A10 | ADDINFO-RULE-061 | new | info table I-049 | Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33 | main: TC-013383, TC-013419, TC-013422 | main |
| A11 | ADDINFO-RULE-057 | new | info table I-072 | Table 038 received → merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns (new v2026-5) pK-30, pI-78–pI-79 | main: TC-013422, TC-013664, TC-013854 | main |
| A12 | VARINFO-RULE-184 | new | info table I-072 | Subsequent MasterCard/Maestro txn whose original response contained K-038 → Table 072 carries the retained TLID (ans, ≤22, special characters allowed) (new v2026-5) pI-78–pI-79 | main: TC-013422, TC-013664, TC-013854 | main |

Not to check - these new / updated rules name other card brands or networks only: VARINFO-RULE-195, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

## B. Points 'to confirm with BUYPASS / SME' that the v2026-5 compendium may answer

None in this run.

## C. Confirm or reject one shown test case per defect group (training labels)

Read the finding in the part's sheet, open the test data at the stated line, and record CONFIRMED (the finding as reported is right) or REJECTED (it is wrong) for that test case, with the defect id of the row and the part's run key. When the row names a compendium basis, cite it with a quote; otherwise cite nothing and explain in --rationale (test design, or a requirement outside the compendium). Groups of awaited client / run-time values (I-xx) and citation checks (Q-xx) are deterministic and need no AI confirmation.

### Main run (main) - run key `mastercard_fleet:main:20261130-170734-afc341`

| # | Defect group | Defect id | Test case | Finding | Compendium basis |
|---|---|---|---|---|---|
| C1 | Follow-on steps send the keyed card's expiry as MMYY instead of YYMM | D-16 | TC-013508 | Card Discretionary Block Data is not valid: `0927` | - |
| C2 | Other negative tests that break a second rule besides the one under test | D-09 | TC-013361 | Prompt Code is not valid: `0080` | - |
| C3 | Card read from the chip or stripe, but the card data is only an MMYY expiry | D-13 | TC-013902 | Card Discretionary Block Data is not valid: `0728` | ELEM-A-RULE-010, ELEM-A-RULE-036 |
| C4 | Totals Request does not match the transactions of the flow | D-01 | TC-013643 | The totals do not match the transactions of the flow: `count 00001, amount 00000000, grand total 00000000` | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 |
| C5 | Negative tests whose premise is not in ATL105 - the expected decline is not justified | C-02 | TC-013460 | The rule this negative test claims to break is not in ATL105: `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Flee` | - |
| C6 | The Terminal Identifier is a generated placeholder, yet the test cases are marked ready | C-03 | TC-013883 | Marked 'ready' although the terminal is a placeholder: `ready` | - |
| C7 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | D-11 | TC-013349 | Prompt Code is not valid: `0080` | - |
| C8 | Positive boundary test: the value is not at the documented limit or is not a valid value | D-15 | TC-013890 | Vehicle Number is not at its documented maximum length: `0042` | - |
| C9 | 'Different terminal' negative tests use a terminal BUYPASS does not know | C-07 | TC-013882 | The 'different terminal' is a generated value not set up at BUYPASS: `None` | - |
| C10 | Expected Response Code not stated for a step, or several codes accepted | C-04 | TC-013461 | The test case accepts several Response Codes instead of one: `any of 0, 2` | - |
| C11 | Expiry format for stored credentials (entry mode 10) not stated | S-01 | TC-013595 | Expiry format for stored credentials is not stated: `0327` | - |
| C12 | Other points to confirm | S-05 | TC-013643 | The completion of an EMV authorization carries no chip data: `(absent)` | - |
| C13 | Totals: Authorization Only (AO) bucket after the flow | S-02 | TC-013643 | The Authorization Only step has no AO bucket in the totals: `FL  ` | - |
| C14 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | S-06 | TC-013745 | The totals do not match the transactions of the flow: `count 00001, amount 00000000, grand total 00000000` | - |

## D. Decisions recorded in earlier runs - respect them

- [ba_logged] C-10 (Tax Type 1 = GST): BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) (BA review (20-11 demo sheet), 2026-11-25)
- [ba_logged] C-10 (Table 048): BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) (BA review (20-11 demo sheet), 2026-11-25)
- [ba_logged] C-12: BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS (BA review (20-11 demo sheet), 2026-11-25)
- [ba_logged] C-11: BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) (BA review (20-11 demo sheet), 2026-11-25)
- [ba_logged] D-02: AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run (BA review (20-11 demo sheet), 2026-11-25)
- [ba_logged] C-02: BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains (BA review (20-11 demo sheet), 2026-11-25)
- [ba_dev_filter] I-02: Not a test data defect - run-time value - Approval Number (and the Segment Length that depends on it) carried forward at run time from the previous step's response - expected in every multi-leg flow (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] I-01: Not a test data defect - environment value - Generated placeholder Terminal Identifier and its State Code; the real terminal is assigned by BUYPASS for execution (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] C-03: Not raised with BA/dev - follows from the placeholder Terminal Identifier - The 'ready' status is questioned only because of the placeholder terminal (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] C-07: Not a test data defect - environment value - Generated Terminal Identifier of the 'different terminal' step (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] D-09 (LINK_ACCOUNTNUMBER): Not raised with BA/dev - client value in a follow-on - Follow-on step holds <AWAITING:AccountNumber>; the card of the original step is carried forward at run time (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] D-09 (FIELD_102): Not raised with BA/dev - environment value - 'No original' tests: the finding is the Terminal Identifier / State Code, an environment value (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] I-03: Not a test data defect - client value - Variable Information table value (for example AVS Table 003) the client still supplies; lengths are recalculated when it is filled in (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] I-09: Not a test data defect - client value - Segment 100 value the client still supplies (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] I-04: Not a test data defect - execution value - Cryptogram, ATC, unpredictable number, TVR / IAD and CA Public Key checksum come from the card, simulator or key load (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] I-05: Not a test data defect - environment value - Device hardware / software / firmware versions (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] I-06: Not a test data defect - execution value - Synthesized network-token and loyalty content; the indicator and segment length findings are kept (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] I-07: Not a test data defect - client value - Decline trigger (test card or amount) is a client value (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] I-08: Not a test data defect - no test data yet - Waiting for the missing input (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [ba_dev_filter] D-15 (<AWAITING:EncryptedPINBlockData>): Not raised with BA/dev - placeholder length - The length measured is the placeholder's, not the test's; other D-15 findings are kept (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [guidance] : A present value that breaks a format or content rule stays a defect, even in a follow-on step - For example the keyed expiry sent as MMYY instead of YYMM in a follow-on (D-16) or totals that do not add up to the flow (D-01) (BA/dev filter (user request 24-11-2026), 2026-11-25)
- [guidance] (test_data_meta valueSubstitutions): Declared stand-in values are not test data defects - From run_set_24_11_mastercard/DELIVERY_CONTRACT.md: run-time values and client inputs are sent as format-valid stand-ins and listed in test_data_meta/<file>.meta.json valueSubstitutions (kind runtime_link / awaiting_client_value) (copilot (delivery contract of run_set_24_11_mastercard), 2026-11-25)
- [ba_logged] I-03 (Table 003): BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready (BA review (20-11 demo sheet), 2026-11-25)
- [guidance] D-10 (leg role void (Transaction Type 8)): A purchase reversal/void - leg role void or reversal, Transaction Type 8 - is a follow-on: it repeats the original's Sequence Number and Approval Number, sends only the account number and the expiry as YYMM, needs no Segment 130, and uses entry mode 02 after an entry mode 90 original. The validator treats the leg role void as a follow-on since 25-11-2026. - Raised by the BA on the 24-11 run (problem 20 of the easy-read sheet): Element 86 gives a purchase reversal/void the original's Sequence Number; Element 5 requires the Approval Number on reversals; Appendix J note 1 and Section 10.1.1.2 limit voids to the account number and expiry. The validator's role lists did not include void, so it took these steps for new purchases. (copilot, on the BA's question of 25-11-2026, 2026-11-25)
- [guidance] (Final Defect Sheet_MasterCard.md artifact format): For future ATL105 validation deliveries, also include Final Defect Sheet_MasterCard.md using the HTML-table Markdown layout of run_set_24_11_mastercard_output\Final Defect Sheet_MasterCard.md: S.No, Test cases / test data included, Defect type, Description, Example test data. Generate it from the current finalized run, not the old findings or counts. - User requested the exact formatted final sheet for every validation and explicitly requested the missing artifact in mastercard_Credit_27_11_24_output on 27 November 2026. (User request (27-11-2026), 2026-11-27)
- [guidance] (Final Defect Sheet_MasterCard.md explanation style): Formatting means the complete run_set_24_11_mastercard_output final-sheet style, not only five columns: same metadata and introductory explanation, row groups and owners, report coverage mapping, flat TC-to-TD lists, specific plain-language descriptions with fix/action, and numbered example steps covering context, actual evidence, expected value and conclusion. No copied easy-read cards, nested Markdown tables, collapsible TC-name tables or JSONC dumps. Use current finalized findings from all three parts and clearly separate unconfirmed findings, open items and rejected reviews. - User clarified on 27 November 2026 that the previously exported five-column sheet was still not understandable in the trained reference style. The fixed validation prompt now explicitly requires this full human-readable deliverable. (User clarification (27-11-2026), 2026-11-27)
- [guidance] (Final Defect Sheet_MasterCard.md literal formatting and signs): Treat run_set_24_11_mastercard_output\Final Defect Sheet_MasterCard.md as the literal final-sheet template: preserve its HTML wrappers and headers, cell blank lines, inline <br>/<br><br>, bold values, italic quoted Name, separate Goal, File with status, real segment/table walkthroughs, bullets •, arrows → and ↔, and exact symbols ✅ ❌ ⚠️ ❌→✅. Replace only run-specific content and adapt row counts to the current findings. Do not omit signs or substitute another layout. Green ticks require a stated verified check or preserved deliberate negative/setup; unresolved findings remain warnings and rejected findings use ❌→✅. - User explicitly clarified that every sign, emoji, tick and formatting detail must match the supplied reference; the 27-11 final sheet now reuses the literal four table templates, and the fixed validation prompt includes this requirement. (User clarification (27-11-2026), 2026-11-27)

## E. Findings on declared stand-ins (one example per kind)

Open the example's test data and its `test_data_meta` sidecar. 'Reported as I-11 / I-12': the finding only compares the declared stand-in with the test case's placeholder or the original step - record CONFIRMED (--defect I-11 / I-12) when the sidecar declares that field and value, REJECTED when it does not. 'Kept': the check does not depend on the substituted value - record CONFIRMED or REJECTED with the original defect id.

### Main run (main) - run key `mastercard_fleet:main:20261130-170734-afc341`

| # | Validator finding | Declared as | Reported as | Findings | Example test case | Field |
|---|---|---|---|---:|---|---|
| E1 | D-09 X_TD_DIFFERS_FROM_TC | awaiting_client_value | I-12 | 118 | TC-013646 | TD-TC-013646.step1.auth-only.json -> Standard Message Data Segment -> AccountNumber |
| E2 | D-06 X_TD_DIFFERS_FROM_TC | awaiting_client_value | I-12 | 7 | TC-013378 | TD-TC-013378.json -> Standard Message Data Segment -> EncryptedPINBlockData |


## Commands

```powershell
python knowledge_base/atl105_kb.py add-finding --run-key <RUN KEY OF THE PART> --tc <TC-ID> --defect <ID|NEW|NONE> --verdict <VERDICT> --rules <RULE-ID> --quote "<words copied from the rule>" --field "<segment -> field>" --observed "<value>" --expected "<value>" --confidence <high|medium|low> --rationale "<why, in one or two sentences>"
python knowledge_base/atl105_kb.py history --run-key <RUN KEY OF THE PART>   # results recorded so far, with their ids
python knowledge_base/atl105_kb.py finalize --run-key mastercard_fleet:main:20261130-170734-afc341
```
