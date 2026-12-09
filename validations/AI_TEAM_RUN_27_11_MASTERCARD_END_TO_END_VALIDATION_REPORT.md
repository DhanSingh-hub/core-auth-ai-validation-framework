# End-to-End Validation Report — AI Dev Team Run 27-11 (Mastercard)

| Item | Value |
|---|---|
| Report date | 27 November 2026 |
| Delivery analysed | `C:\Users\F5QGZOJ\Downloads\mastercard_credit_27-11` (the `Downloads\27-11` folder is a byte-identical copy of the credit package's test cases, test data, BRs and scenarios — verified by SHA-256) |
| Builds | Mastercard Credit `mastercard-credit-generated-942cca839b`; Data Element Validation `…-5040fa4fe6`; Terminal & Host Operations `…-0cdd09bc67` — run `20261127T084241175056Z`, state **CANDIDATE** |
| Specification baseline | BUYPASS ATL105 Message Format Specifications **2026-4** (09 Oct 2026); page numbers refer to this version |
| Compared with | Run 24-11 (`run_set_24_11_mastercard`) and its [detailed defect report](./AI_TEAM_RUN_24_11_MASTERCARD_DETAILED_DEFECT_REPORT.md) |
| Method | Independent static validation of every test case, every wire test-data file and every sidecar (the 24-11 validator with the refinements listed in §3); producer verdicts not used as evidence; every 24-11 defect case re-checked in the new run; highest-impact claims re-checked by a second reviewer |
| Evidence | [MC_Credit_27-11_Validation_Evidence](./MC_Credit_27-11_Validation_Evidence/) — [defect_register.csv](./MC_Credit_27-11_Validation_Evidence/defect_register.csv), [findings.csv](./MC_Credit_27-11_Validation_Evidence/findings.csv), [case_disposition.csv](./MC_Credit_27-11_Validation_Evidence/case_disposition.csv), [previous_defect_regression.csv](./MC_Credit_27-11_Validation_Evidence/previous_defect_regression.csv), [case_mapping.csv](./MC_Credit_27-11_Validation_Evidence/case_mapping.csv), [inventory.json](./MC_Credit_27-11_Validation_Evidence/inventory.json) |

---

## 1. Executive summary

**Verdict: clearly better than 24-11, but still not acceptable for execution or sign-off.**

The package is well linked: every referenced file exists and parses, and multi-leg flows have the right legs. Three of the largest 24-11 defect families are fixed:

- **DEF-05:** follow-on expiry format, 109 cases.
- **DEF-08:** Seg 130 length, 12 cases.
- **RV-02:** Mail/Phone reversal and void expiry, 27 cases.

The credit population was also cleaned of infeasible, false-premise and duplicate cases.

However, **242 of 1,857 test cases (13.0%) still have at least one confirmed defect**:

- **186 cases** fail the same checks used in 24-11 (24-11: 316, a 41% reduction).
- **14 Data Element boundary cases** fail a value-domain check added after the second review. The same invalid values were already present in 24-11 but were not reported then.
- **42 cases** fail only the new step-precondition check (DEF-17).

**The Data Element Validation package has made no progress.** All 132 defective cases carry problems that already existed in 24-11:

- 117 were reported as defects then.
- 1 (TC-009973) was reported as a review item.
- 14 were missed by the 24-11 validation.

| Measure | Mastercard Credit | Data Element Validation | Terminal & Host Ops | Total 27-11 | Total 24-11 |
|---|---:|---:|---:|---:|---:|
| Test cases | 839 | 805 | 213 | **1,857** | 1,993 |
| Test-data legs (files) | 1,440 | 804 | 46 | **2,290** | 2,380 |
| Cases with ≥1 confirmed defect | **110** | **132** | 0 | **242** | 316 |
|  – wire / test-logic defects (same checks as 24-11) | 68 | 118 | 0 | 186 | 316 |
|  – invalid boundary value only (check added after review; also present in 24-11) | 0 | 14 | 0 | 14 | (not detected) |
|  – step-precondition defect only (new check, DEF-17) | 42 | 0 | 0 | 42 | – |
| Cases with review items only ¹ | 363 | 136 | 36 | 535 | 429 |
| Cases with no finding (not a certification) | 366 | 537 | 177 | 1,080 | 1,248 |
| Producer status `ready` | 1 | 66 | 6 | 73 | 74 |
| `ready` cases with a confirmed defect | 0 | 0 | 0 | **0** | 0 |
| Negatives with more than one fault on the wire | 8 of 269 | 44 of 641 | – | **52** | 94 |

¹ Includes items needing a BA/SME/BUYPASS decision, client inputs and citation observations. 43 Data Element and 7 Operations cases have *only* an unlocatable citation.

**Fixed since 24-11 (verified in the raw files)**

| 24-11 item | Evidence in 27-11 |
|---|---|
| **DEF-05:** keyed / COF / fallback follow-ons sent MMYY (109 cases) | TC-009032: keyed `0928` → reversal `2809`. TC-009200: COF `1228` → TOR `2812`. New 3-step TC-009309: `0427` → completion `2704` → reversal `2704`. All 181 follow-on legs (152 cases) whose root original is keyed, COF or fallback now send YYMM (24-11: 159 legs copied MMYY). |
| **RV-02:** same issue on Mail/Phone Reversal / Void of Return (27 cases) | TC-009177: `0527` → Mail/Phone Reversal `2705`. |
| **DEF-08:** Seg 130 length ignored the chip data (12 cases) | TC-009720: `0201` (24-11: `0054`). TC-010193: `0205` (24-11: `0058`). |
| **DEF-10:** foreign / skeleton segments in negatives (3) | Cases removed |
| **DEF-15:** impossible decision-table rows (6) | The infeasible rows (offline PIN on magnetic stripe, keyed, fallback and mobile; Track 1 on keyed) are now dropped as wire duplicates of the plain happy paths (`MERGED_DUPLICATE_WIRE` in `test_case_skips.json`). The remaining offline-PIN rows are EMV, and the Track 1 rows are magnetic stripe. |
| **DEF-04, credit part:** false-premise "segment omitted" negatives (3) | Cases removed. The producer's skip log now also has a `NEGATIVE_PREMISE_NOT_ON_WIRE` guard. |
| **RV-04, PIN part:** random alphanumeric PIN blocks | PIN blocks are now hex. 13 of 19 cases are fixed. |

**Still open — fix first**

1. **The Data Element boundary and negative composer is unchanged (132 cases).** Most of these are High.
   - Boundary tests still don't send their boundary (DEF-01, 36).
   - Positive boundaries use invalid values (DEF-02, 25). This is 11 cases reported on 24-11 plus 14 with zero/`AAAA` fillers such as Sequence Number `000000` or Totals Date `000000`, found now but already present in 24-11.
   - Negatives have no trigger or no test data (DEF-04, 10).
   - 44 negatives carry extra unintended faults (DEF-06/07/09/11/12).
2. **Credit context coherence (66 cases), plus 2 credit negative carriers with an extra fault (DEF-03, DEF-09):**
   - Unattended CAT fuel EMV data says *attended* (9F35 = `22`) — DEF-13, 51 cases.
   - MOTO COF follow-ons switch Table 030 from `2100` to `0100` — DEF-14, 11.
   - The split-tender 9F02 runtime link is missing from the sidecar's executable substitution list — DEF-16, 6 (2 overlap with DEF-13).
3. **New — DEF-17 (42 cases, 50 legs).** Every Void of a Merchandise Return leg runtime-links the Approval Number from the return's response, but its new step precondition (`requires_prior_outcome`) is `any`. If the return is declined, the harness will still send the void instead of declaring the run INCONCLUSIVE. For the 24 negative voids this can produce a **false pass**: the void is declined for the wrong reason.
4. **The credit package is delivered without its own build manifest, `MANIFEST.json`, delivery contract, `coverage/` or `reports/`.**
   - The 24-11 delivery had the first three at its root.
   - The main package's file integrity therefore can't be hash-verified, and its acceptance gates and self-audit can't be read.
   - `TRACEABILITY.md` points 15 times to `coverage/composition_gaps.csv`, which isn't delivered.
   - The aggregate traceability gate is **FAIL**.
5. **Producer tooling issues are unchanged:**
   - Track 1 false rejects (TL-01).
   - The "Nonfuel Amount" parameter is enforced on Totals-only flows (TL-02).
   - 11 cases can't be evaluated (TL-03).
   - The verifier rejects an 8-digit Nonfuel Amount but passes 8-digit Fuel and Tax amounts (TL-07).
   - Operations now ships 2 unresolved **High** self-audit findings (TL-06, new).

---

## 2. Delivery inventory and structural integrity

| Check | Mastercard Credit (root) | Data Element Validation | Terminal & Host Ops |
|---|---|---|---|
| Build / parent | `942cca839b` / parent `231d3c597a` | `5040fa4fe6` / parent **`7eee4463ee`** (not in the delivery; the delivered credit build is `942cca839b`) | `0cdd09bc67` / parent `5040fa4fe6` |
| `build_manifest.json` | **absent** (24-11: present) | present: CANDIDATE; summary says `test_cases 805` but `reused 813` (stale counter) | present: CANDIDATE |
| `MANIFEST.json` | **absent** (24-11: present, 45 files missing) | 1,637 files listed: 0 absent, **0 hash mismatches**, 0 unlisted | 120 listed: 0 absent, 0 mismatches |
| `DELIVERY_CONTRACT.md` | **absent** (24-11: present) | present | present |
| `coverage/`, `reports/` | **absent** | present | present |
| Test cases (24-11) | 839 (973) | 805 (813) | 213 (207) |
| JSONL lines unparsable / duplicate IDs | 0 / 0 | 0 / 0 | 0 / 0 |
| Test-data files = distinct references | 1,440 = 1,440 | 804 = 804 (+1 case with no reference — DEF-04) | 46 = 46 (170 device checkpoints have no request by design) |
| Missing / orphan files; missing / orphan sidecars | 0 / 0; 0 / 0 | 0 / 0; 0 / 0 | 0 / 0; 0 / 0 |
| Multi-leg cases whose file count ≠ step count | 0 | – | 0 |
| `run_set.json` counts vs actual | match | match | match |
| Producer verification | PASS 837, REJECT 2 | PASS 784, REJECTED_FINAL 21 | PASS 41, REJECTED_FINAL 2, N/A 170 |
| Status | needs_client_input 618 · pending_sme 134 · requires_review 84 · blocked_verification 2 · **ready 1** | needs_client_input 714 · ready 66 · blocked_verification 21 · requires_review 3 · blocked_no_test_data 1 | requires_review 165 · needs_client_input 40 · ready 6 · blocked_verification 2 |
| Response oracle tiers | ASSERT 405 · INFER 252 · FLAG 182 | ASSERT 684 · INFER 81 · FLAG 40 | ASSERT 1 · INFER 28 · FLAG 14 · N/A 170 |

**Aggregate traceability**

`TRACEABILITY.md` lists 3 BRs, 248 scenarios and 1,857 cases, with 96 scenarios awaiting SME and **15 orphan scenarios** (24-11: 14).

- **Gate:** "every scenario has test cases or is awaiting SME" → **FAIL**.
- **Summary vs body:** the summary table reports **1,472 legs / 1,472 leg files**, but the same document and `traceability/test_data_index.csv` list **2,290** leg files. The index reconciles exactly with the delivered files. The 24-11 summary had the same flaw (1,540 vs 2,380).
- **Status:** every non-ready credit case declares awaited inputs, and the single `ready` credit case declares none. Credit status is therefore consistent with the sidecars.

---

## 3. Scope, method and severity

**In scope:** all three packages — test-case records, the 2,290 wire test-data files and their sidecars, manifests, delivery contracts, coverage and traceability outputs.

**Checks.** Every check implemented for 24-11 was re-run. These cover:

- Wire structure: segment counts, types and lengths for Seg 100/111/130/102/105, and table lengths.
- Field formats: Prompt Code, Information Byte, Terminal ID, PAN, Card Discretionary Block Data by entry mode, PIN block, amounts including the MasterCard 7-digit limit, sequence and approval numbers, and Tables 005/030/031.
- Scenario semantics: entry mode, attended vs CAT context vs Table 030 vs EMV 9F35, Seg 130 for chip reads, 9F02/9C/CVM, and segment applicability.
- Flow linkage: follow-ons keep sequence, terminal, PAN and entry mode; approval numbers are runtime-linked; follow-on expiry format; Table 030.
- Test intent: the negative trigger is on the wire and is the *only* fault; boundary values are present and valid; decision-table claims are realised.
- Oracles: response codes vs case names, partial approval `F`, AVS `3`/`4`, totals `5/6/B/D/N/W` (E83 p.404-405).
- Citations: each `spec_basis` quote is located on its cited page (±1).
- Cross-case: sequence-number reuse per terminal and terminal-capability consistency.

The full list is in [validate_run.py](./MC_Credit_27-11_Validation_Evidence/validate_run.py).

**Changes to the validator for 27-11**

1. **Follow-on chains.** A follow-on's expiry is now compared with the *root* original. The new 3-step flows (Authorization Only → completion → reversal/TOR) reverse the completion, which already carries YYMM. Without this change six correct legs would have been reported as DEF-05 (false positives — removed).
2. **Step preconditions.** New check `FO-PRIOR-UNGUARDED` (→ DEF-17). The contract field `tx_legs[].requires_prior_outcome` must be `approved`/`partial` whenever the leg runtime-links the Approval Number of an earlier response.
3. **Added after the second review.**
   - Positive boundary fillers are now checked against the documented value domain of Sequence Number, Totals Date, Currency Code, Host Discount Timestamp, Card Table Type, Prompt Code Pending and Card Label. This adds 14 cases to DEF-02; the same values were in 24-11.
   - Follow-ons that drop the original's Table 030 are reported (→ RV-13).

**Regression method.** Case IDs were renumbered (24-11 `TC-000001…` → 27-11 `TC-008853…`). Cases were therefore matched on package + scenario + acceptance context + name:

| Package | Matched | Removed | Added |
|---|---:|---:|---:|
| Credit | 801 | 172 | 38 |
| Data Element Validation | 805 | 8 | 0 |
| Operations | 111 | 96 | 102 (mostly re-keyed device checkpoints) |

Every 24-11 defect-register row was then re-evaluated on its matched 27-11 case: [previous_defect_regression.csv](./MC_Credit_27-11_Validation_Evidence/previous_defect_regression.csv).

**Not claimed**

- Host or simulator execution.
- Cryptographic validity of EMV data and PIN blocks.
- Correctness of client-supplied values. **Mock / client-configurable values** (card numbers, terminal IDs, amounts, approval numbers, device versions) are not defects unless their *format* is invalid for the element, or they contradict the stated scenario.

**Severity**

- **High:** the case cannot prove its objective, or it breaks a mandatory ATL105 rule.
- **Medium:** the data contradicts the stated scenario or execution contract in a bounded set of conditions.
- **Low:** redundant or cosmetic.
- **Review:** needs a BA / SME / BUYPASS decision or a client input.

**Independent review.** A second reviewer re-checked the eleven highest-impact claims directly against the raw files and the spec.

- All eleven were confirmed.
- Two were narrowed in wording: DEF-16, and DEF-04 (already self-blocked by the producer).
- The reviewer also found 14 additional invalid boundary values and the Table 030 follow-on pattern. Both are now included (§13).

---

## 4. Were the 24-11 defects fixed? — regression status

| 24-11 ID | Defect (24-11) | 24-11 cases | 27-11 cases | Status in 27-11 |
|---|---|---:|---:|---|
| DEF-01 | Boundary test does not carry its boundary value | 37 | 36 | **Open.** All 36 Data Element cases unchanged; the credit case was removed. |
| DEF-02 | Positive boundary uses an invalid value | 12 | 25 | **Open.** The 11 Data Element cases are unchanged and the credit case was removed. 14 further Data Element cases with invalid fillers (`000000`, `AAAA`, …) were already in 24-11 but were not reported then. |
| DEF-03 | Trailing Seg 100 "omitted" field still transmitted | 11 | 11 | **Open.** Unchanged. |
| DEF-04 | Negative with no trigger, false premise or no data | 13 | 10 | **Partly closed.** 3 credit false-premise cases removed. The 9 vacuous Data Element negatives and the no-data case are unchanged (the producer self-blocks them, so they never run). |
| DEF-05 | Follow-on of keyed/COF/fallback original sends MMYY | 109 (127 legs) | **0** | **Fixed.** |
| DEF-06 | Card-read negative carrier with expiry-only data | 27 | 26 | **Open.** 1 credit case removed. |
| DEF-07 | Account Number `TOTALS REQUEST` | 3 | 3 | **Open.** |
| DEF-08 | Seg 130 length ignores the chip data | 12 | **0** | **Fixed.** |
| DEF-09 | Variable Information mutations break Seg 111 framing | 3 | 4 | **Open.** 3 unchanged, plus TC-009973 (§6). |
| DEF-10 | Foreign / skeleton segments in negatives | 3 | 0 | **Closed by removal.** |
| DEF-11 | EMV Additional Information violates App. T | 12 | 12 | **Open.** |
| DEF-12 | Data Element carriers contradict MasterCard credit rules | 9 | 9 | **Open.** |
| DEF-13 | 9F35 attended in unattended CAT context | 57 (59 legs) | 51 (53 legs) | **Open.** 49 carried over, 8 removed, 2 new 3-step CAT flows. |
| DEF-14 | MOTO COF follow-on switches Table 030 | 10 (12 legs) | 11 (13 legs) | **Open.** All 10, plus new TC-009196. |
| DEF-15 | Impossible decision-table combinations | 6 | 0 | **Closed.** Infeasible rows are dropped as wire duplicates of the happy paths. |
| DEF-16 | Split-tender 9F02 runtime link missing from the sidecar's executable substitutions | 6 | 6 | **Open.** |
| OBS-01 | Mid-segment "omitted" duplicates "sent empty" | 101 | 98 | **Open** (14 `ready`). |
| RV-02 | MMYY on Mail/Phone Reversal / Void of Return | 27 | **0** | **Fixed.** |
| RV-04 | Provisional values not in the element's layout | 19 | 6 | **Partly fixed** (PIN blocks are now hex). |
| TL-01 / TL-02 / TL-03 | Producer verifier issues | 2 / 2 / 11 | 2 / 2 / 11 | **Open** (§7). |
| CT-03 / CT-04 / CT-06 | Untested behaviours, client-flow report, BR catalogue | – | – | **Open** (§9). |
| CT-05 | Incomplete package | 45 files missing | Credit manifest/contract/build manifest/coverage/reports absent | **Open, worse visibility.** |
| CT-07 | Citations | Credit/DE clean | DE: 63 of 184 quotes not locatable | **Regressed for Data Element** (§9). |

---

## 5. Defect summary — run 27-11

| ID | Sev | Defect | Cases | Legs | Package(s) | vs 24-11 |
|---|---|---|---:|---:|---|---|
| DEF-01 | High | Boundary test does not carry the boundary value it claims | 36 | 36 | DE | Still open |
| DEF-02 | High | Positive boundary uses an invalid value (IB `A`; 8-digit MasterCard amounts; indicator `000`; zero / `AAAA` fillers) | 25 | 25 | DE | Still open (11) + previously unreported (14) |
| DEF-03 | Medium | Trailing Seg 100 field "omitted" is still transmitted | 11 | 11 | DE 10, Credit 1 | Still open |
| DEF-04 | High | Negative has no trigger on the wire, or no test data | 10 | – | DE | Still open (credit part closed) |
| DEF-06 | High | Card-read negative carrier sends expiry-only card data | 26 | 26 | DE 25, Credit 1 | Still open |
| DEF-07 | Medium | Account Number literal `TOTALS REQUEST` in financial negatives | 3 | 3 | DE | Still open |
| DEF-09 | High | Variable Information mutations break Seg 111 framing / chip context | 4 | 4 | DE 3, Credit 1 | Still open |
| DEF-11 | Medium | EMV Additional Information carriers violate Appendix T | 12 | 12 | DE | Still open |
| DEF-12 | Medium | Data Element carriers put fields MasterCard credit does not allow | 9 | 9 | DE | Still open |
| DEF-13 | Medium | EMV 9F35 = `22` (attended) in unattended CAT context | 51 | 53 | Credit | Still open |
| DEF-14 | Medium | MOTO COF follow-on changes Table 030 presentation 2100 → 0100 | 11 | 13 | Credit | Still open |
| DEF-16 | Medium | Split-tender step 2: 9F02 runtime link missing from the sidecar's executable `valueSubstitutions` | 6 | 6 | Credit | Still open |
| **DEF-17** | Medium | Void of Return leg runtime-links the Approval Number but its step precondition is `any` | **42** | **50** | Credit | **New** |
| OBS-01 | Low | Mid-segment "omitted" negatives duplicate "sent empty" negatives | 98 | 98 | DE 97, Credit 1 | Still open |

Cases can belong to several families; the 242 total counts each case once. DEF-05, DEF-08, DEF-10 and DEF-15 have no cases in this run. The full lists are in [defect_register.csv](./MC_Credit_27-11_Validation_Evidence/defect_register.csv).

---

## 6. Detailed defects

Each defect below shows the test case, the test-data file, what the file **has**, what it **should have**, and **why it matters**. The test-data files are under `test_data/` in the credit package, or `data_element_validation/test_data/` for Data Element cases (DE).

### DEF-01 — Boundary test does not carry the boundary value · High · 36 DE cases

Cases named "*X exactly at its documented maximum length / range minimum / range maximum is accepted*" send a normal value, or nothing at all.

| Example | Claimed | Has (test data) | Should have |
|---|---|---|---|
| TC-009768 `TD-TC-009768.json` | Nonfuel Amount at 7 bytes → approved | **No amount** (`NonfuelAmount` empty) | A 7-digit amount, e.g. `9999999` |
| TC-009740 | Terminal Identifier at 22 bytes | `JX41894821001` (13 bytes); not declared as an awaited client value | A 22-byte TID, or declare it `awaiting_client_value` |
| TC-009883 | Totals Grand Total = range maximum 99999999 | `00000000` | `99999999` |
| TC-010198 / TC-010199 | EMV Chip Data Length = `000` / `999` | `147` | The claimed value, with consistent chip data |
| TC-010217 | EMV Additional Information at 984 bytes | `EMVYES` (6 bytes) | — (see DEF-11: the 984-byte value is in the wrong cases) |
| TC-009979 / TC-009980 | Variable Information Length = 1 / 999 | Tables of length `003`, `002`, `010` | A table of length 1 / 999 |

**Why it matters:** a pass proves nothing about the boundary. The full list (36) includes TID boundaries in 11 message types, Totals counts and amounts, and Pump/Lane, Fuel, Tax and Cash amounts.

### DEF-02 — Positive boundary uses an invalid value · High · 25 DE cases

"*X exactly at its documented maximum length / range … is accepted*" cases fill the element with a value of the right length that the element does not allow.

| Example | Has | Rule |
|---|---|---|
| TC-009735 (Seg 100), TC-009828 (Totals), TC-009909 (E-mail), TC-010042, TC-010094 | Information Byte = `A`, expected approved `0` | E44 p.386: only `?`, `0`, `1` |
| TC-009771 (Nonfuel), TC-009765 / TC-009766 (Fuel), TC-009777 / TC-009778 (Tax) | `00000001`, `99999999`, `09999999` (8 digits), expected approved | E58 p.393, E41 p.385, E99 p.415: 7 digits for every card type except American Express |
| TC-010203 | EMV Additional Information Indicator `000` with a 984-byte random payload | App. T p.701: `001` only |
| TC-009934 (E-mail), TC-010000 (TransArmor), TC-010034 (Proprietary Load), TC-010132 (Totals + Proprietary), TC-010240 (CAPK) — *previously unreported* | Sequence Number `000000` | E86 p.409: `000001`–`999999`. The same message types' range-minimum cases correctly send `000001`. |
| TC-009845, TC-010111 — *previously unreported* | Totals Date `000000` | E105 p.419: MMDDYY, `111111`–`555555` or `999999` |
| TC-010081, TC-010145 — *previously unreported* | Host Discount Timestamp `000000000000` | E179 p.473: `CCYYMMDDHHMM` |
| TC-010070 / TC-010054 / TC-010161 — *previously unreported* | Card Table Type `0000` / Prompt Code, Pending `AAAA` / Card Label `AAAA` | p.471: `0001`–`0006`; E182 p.475: `0901`/`0902`/`0904`/`0981`; E13 p.372: `CC`, `TE`, `AO`, … |
| TC-009874, TC-010150 — *previously unreported* | Currency Code `000` | p.376 / App. L (valid currency codes). Low impact: p.376 says the host ignores this field. |

**Why it matters:** a correct host must decline these "positive" cases, or the boundary is exercised with a meaningless value.

- The producer's own verifier agrees only on TC-009771 (`RULE_CHECK_MISMATCH … actual 8`). Its 8-digit Fuel and Tax siblings pass, which is TL-07.
- The 14 "previously unreported" cases have identical values in 24-11 (e.g. TC-001295 = TC-010054). The 24-11 validation checked only a few element domains.

### DEF-03 — Trailing "omitted" field still transmitted · Medium · 11 cases

- **Example:** credit TC-009717 "Manual / Keyed Mail/Phone Purchase Required field Partial Approval Indicator omitted → declined".
- **Has:** `ApprovalNumber`, `LocalDateandLocalTime` and `PartialApprovalIndicator` are all present and empty, and Seg 100 length `071` counts their separators.
- **Should have:** p.223 says "trailing fields within the data segment that are not needed should not be transmitted". The omission should drop those fields and recompute the length (`068`).
- **Other cases:** DE TC-010359, TC-010393…10397, TC-010403, TC-010431…10433.

### DEF-04 — Negative has no trigger or no test data · High · 10 DE cases

| Case | Has | Should have |
|---|---|---|
| TC-009989 … TC-009997 "Required field Variable Information Indicator / Length / Variable Information sent empty" | Normal tables, e.g. TC-009989 sends `005/003/051`, `031/002/12`, `030/010/0100000004` — nothing is empty | The named field sent empty. The producer's verifier also reports `VACUOUS_NEGATIVE_TEST`. |
| TC-009986 "Variable Information Length one more than the length of Variable Information" | **No test-data file** (`blocked_no_test_data`) | A request with length = data + 1 |

All ten are already blocked by the producer (`REJECTED_FINAL` / `blocked_no_test_data`), so they cannot run and give a misleading result. The defect is that the generator still cannot produce these tests two runs later, leaving the rules uncovered.

### DEF-06 — Card-read negative carriers send expiry-only card data · High · 26 cases

- **Example:** DE TC-009743 (Prompt Code over max) uses an EMV contact carrier (Table 005 `051`, Seg 130 present) with `CardDiscretionaryBlockData = 1029`. Credit TC-009724 (Petroleum CAT contactless, Prompt Code empty) sends `0527` with entry `07`.
- **Rule:** E12 p.371 — a card read sends track (equivalent) data (YYMM + service code + discretionary data). Expiry-only data belongs to keyed entry.
- **Why it matters:** the negative carries a second fault, so a decline can't be attributed to the target.
- **Cases:** TC-009743…9746, 9748, 9814…9819, 10356, 10357, 10379, 10380, 10384, 10385, 10400, 10401, 10422…10427, and credit TC-009724.
- **Positive legs are clean.**

### DEF-07 — Account Number `TOTALS REQUEST` in financial negatives · Medium · 3 DE cases

TC-009749, TC-009751 and TC-009807 (Card Discretionary Block Data mutations) send `AccountNumber = "TOTALS REQUEST"`. This is the loyalty-totals literal of E2 (p.366), not a card number. The intended fault is in the card data (e.g. TC-009749 sends 52 × `A`, one over the maximum), so the invalid account number is a second, unintended fault.

### DEF-09 — Variable Information mutations break Seg 111 framing / chip context · High · 4 cases

| Case | Has | Problem |
|---|---|---|
| Credit TC-009729, DE TC-009981 ("Variable Information one byte over max") | Table 005 carries ~983 `A`s; Seg 111 length `1019` vs rendered 1020 | Off by one, and above the segment's 999-byte maximum (3-digit length field, p.168) |
| DE TC-009982 (character type) | Seg 111 length `1018` vs rendered 1019 | Same |
| DE TC-009973 ("Variable Information Indicator one byte under its fixed length") | The real Table 005 is renamed `AA`; a new Table 005 = `010` (**keyed**) is appended to an **EMV chip** carrier, with keyed expiry `0532` and Seg 130 present | Chip data on a keyed entry is a second fault. In 24-11 this case appended an invalid placeholder (RV-04); now it appends a valid but contradictory code. |

### DEF-11 — EMV Additional Information carriers violate Appendix T · Medium · 12 DE cases

App. T p.701 defines request table `001` as a fixed 6 bytes: `EMVYES` / `EMVNOT`.

- **Has:** the indicator negatives TC-010202, TC-010204…10206, TC-010229…10231, TC-010406 and TC-010440…10442 carry a **984-byte random payload** with length `984`. For example, TC-010202 has indicator `0000` (the intended mutation) plus `XPXZRQBX814S3CAQ…`. Boundary TC-010203 carries the same payload with indicator `000` (also DEF-02).
- **Why it matters:** the random payload is an unintended second fault. The genuine maximum-length boundary (TC-010217) sends only `EMVYES` (DEF-01).

### DEF-12 — Data Element carriers contradict MasterCard credit rules · Medium · 9 DE cases

| Case(s) | Type | Has | Rule |
|---|---|---|---|
| TC-010361, TC-010410 "Maximal field-inclusion profile request is accepted" | **Positive** | Cash Amount `1`, Pump/Lane `1`, Fuel `1`, Tax `1`, Local Date/Time `0615251430` on an original purchase. TC-010410 also has a PIN block with signature CVM and 9C `09`. | p.160 (no cash back for MasterCard credit); E49 p.388 |
| TC-009783, TC-009784 | Boundary "Cash Amount … is accepted" | Cash Amount on MasterCard credit; 9C `09` | p.160 |
| TC-009794 | Boundary "Approval Number at 6 bytes" | `AAAAAA` on an original purchase, making it a preauthorized capture | E5 p.368 |
| TC-009798 | Boundary "Local Date and Local Time at 10 bytes" | `0000000000` on an original | E49 p.388 |
| TC-009753 | Boundary "Encrypted PIN Block at max length" | PIN block with signature CVM (9F34 `5E0302`) | 10.14.3 |
| TC-009805, TC-009806 | Negative "Seg 100 length ±1" | Built on the maximal carrier, giving five extra faults | Single-fault design |

### DEF-13 — EMV Terminal Type contradicts the unattended CAT context · Medium · 51 credit cases (53 legs)

- **Example:** TC-009594 "SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved".
- **Has:** Transaction Type `4` (customer-activated) and Table 030 `1000000007` (unattended fuel machine, App. Q p.693), but EMV **9F35 = `22`** (merchant attended).
- **Should have:** an unattended terminal type (`24`/`25`/`26`, or `34`–`36`). 9F35 and 9F33 should be derived from the acceptance context.
- **Scope:** PETROLEUM-UNATTENDED (41 legs) and MCC 5542 (12 legs); 36 positive and 17 negative legs. The chip data is a platform template, marked "provisional platform default" in the sidecar's field list, but it is **not** declared as an awaited client value.
- **New in this run:** the 3-step CAT flows TC-009624 and TC-009636 copy the same template.
- **Caveat (second review):** the 9F35 value coding comes from the EMV specification, not ATL105 (ATL105 p.478 only requires chip values to be exact). Every EMV leg in the package carries `22`, which is correct for attended contexts. If the client's harness replaces the whole chip data block at execution, this becomes a configuration item. As delivered, the test data contradicts its own scenario.

### DEF-14 — MOTO COF follow-ons switch Table 030 presentation · Medium · 11 credit cases (13 legs)

- **Example:** TC-009200 "Credential on File Mail/Phone Purchase (no response), then Time-out Reversal".
- **Has:** the original Table 030 is `0102100004` (presentation `2100` = mail/telephone order, App. Q p.696), but the TOR sends `0100100004` (presentation `0100` = customer present).
- **Should have:** the original's POS condition, because a follow-on reverses the same transaction. The package contradicts itself: the completions (5 legs) and Mail/Phone Reversals (6 legs) of the same COF mail/phone originals **keep** `0102100004`.
- **Cases:** TC-009196 (new), 9197, 9200, 9202, 9203 (TOR); 9415, 9416, 9419, 9421…9423 (cancellation). In the previous run, 10 of these also had the MMYY defect, which is now fixed.

### DEF-16 — Split-tender step 2: 9F02 runtime link missing from the executable substitution list · Medium · 6 credit cases

- **Example:** TC-008877, step 2.
- **What the test case declares:** two runtime substitutions — the Nonfuel Amount (remaining balance) and "EMV Chip Data tag **9F02** = … this leg at execution".
- **Has:** the sidecar `TD-TC-008877.step2.split-tender.meta.json` records the 9F02 link in its descriptive `runtimeSubstitutions`. Its executable `valueSubstitutions` list, the one the harness replaces under the delivery contract, has only the Nonfuel Amount (`750`). 9F02 therefore keeps `000000000750` when the real balance differs.
- **Cases:** TC-008877, 8921, 9220, 9244, 9628, 9640 — all the EMV split-tender legs.

### DEF-17 — Void of Return not guarded on an approved return · Medium · 42 credit cases (50 legs) · **NEW**

- **Example:** TC-009431 "EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved".

| Leg | Has | Should have |
|---|---|---|
| Step 2 void (`TD-TC-009431.step2.void-return.json`) | Approval Number `O1BUQA`, which the sidecar marks `runtime_link` "`<ApprovalNumber from step 1 response>`" | — |
| Step 2 `tx_legs` | `requires_prior_outcome: "any"` (`prior_outcome_basis: null`) | `approved`, because the void needs the return's Approval Number (E5 p.368) |

- **Why it is a defect:** the delivery contract says the harness checks `requires_prior_outcome` before sending a step. When the condition does not hold, the run is INCONCLUSIVE, never pass or fail.
  - With `any`, a declined return still lets the void go out, with a stand-in approval number the host has never issued.
  - Positive voids then fail for the wrong reason.
  - The 24 **negative** voids ("with Sequence Number / Terminal Identifier different", "void twice") can **pass falsely**, because the decline is caused by the missing approved return rather than the tested fault.
- **Contrast:** every other follow-on is guarded correctly — completion, cancellation and reversal = `approved`, TOR = `no_response`, partial flows = `partial`. ATL105 groups the Void of Merchandise Return with these follow-ons in three places: p.310, p.365 and p.372 ("Follow-on transactions (Reversals, Completions, Cancellations, Void of Merchandise Return, and Timeout reversals)"). Nothing in the spec exempts it.
- **Likely root cause (second review):** the `void_return` link definition omits the Approval Number link, although `steps[].runtime_substitutions` contains it.
- **Scope:** 5 flow patterns × 8 entry modes (plain void, sequence differs, terminal differs, void twice, void + totals), plus 2 link-identifier variants. Statuses: needs_client_input 18, requires_review 14, pending_sme 10.
- **Fix:** set `approved` for `void_return`. Also add a release check: "a runtime link from step N's response ⇒ `requires_prior_outcome` ∈ {approved, partial}". The producer's existing `LEG_PRECONDITION_MISSING` check only tests that the field is present.

### OBS-01 — Mid-segment "omitted" negatives duplicate "sent empty" · Low · 98 cases (14 `ready`)

A mid-segment field always keeps its Field Separator (p.223, p.270). "Required field X omitted" therefore produces the same wire as "Required field X sent empty". Examples: TC-010354 (Information Byte) and TC-010355 (Terminal Identifier, `ready`). Merge these cases, or define field misalignment as its own structural fault.

---

## 7. Producer verification and tooling

| ID | Cases | Finding | Status vs 24-11 |
|---|---|---|---|
| TL-01 | TC-008960, TC-009000 | Verifier rejects spec-conformant Track 1 data (`TEST/CARDHOLDER^3005…`) as "outside AN". E12 p.371 defines Track 1 data as everything after the first `^`, so the data is valid and the verifier is wrong. | **Open.** Two valid positives remain `blocked_verification`. |
| TL-02 | TC-010722, TC-010726 | Totals-only flows are blocked by `PARAMETER_NOT_PLACED: Nonfuel Amount` — there is no financial leg to carry it | **Open** |
| TL-03 | TC-009814…816, TC-010378…382, TC-010422…424 (11) | `RULE_CHECK_UNEVALUABLE`: the verifier can't read the dimensions once Prompt Code is empty or omitted | **Open** (8 of the 11 also carry DEF-06) |
| TL-04 | 11 | Producer and independent validation **agree** on TC-009989…997 (vacuous), TC-009986 (no data) and TC-009771 (8-digit amount) | Consistent |
| TL-05 | Build | All three builds are CANDIDATE. The credit acceptance gates and self-audit can't be inspected because its `build_manifest.json` / `coverage/` are not delivered. | **Open, worse visibility** |
| **TL-06** | TC-010648, TC-010701 | **New:** the Operations self-audit reports **2 High** `H-PRESENCE` findings (24-11: 0). Device checkpoints for card-absent / tokenization rules (BR-39-2 "A TOR is created for unsuccessful…", BR-154-3 "Payment Tokenization Usages") are tagged with entry mode MAGSTRIPE. They are shipped unresolved. | **New** |
| TL-07 | TC-009771 vs TC-009765, 9766, 9777, 9778 | The verifier rejects an 8-digit Nonfuel Amount (`RULE_CHECK_MISMATCH`) but passes 8-digit Fuel and Tax amounts, which have the same MasterCard 7-digit limit (E41 p.385, E99 p.415) | Inconsistent rule coverage |

---

## 8. Items needing a BA / SME / BUYPASS decision or client input (not counted as defects)

| ID | 24-11 → 27-11 | Item | Recommendation |
|---|---|---|---|
| RV-01 | 93 → 114 | Preauthorized completions omit Local Date and Local Time. E49 p.388: it "is only sent in a POS and CAT Capture transaction" and identifies the preauthorized transaction. The new 3-step flows add 21. | Confirm whether LDT is expected on completions |
| RV-02 | 27 → **0** | MMYY on Mail/Phone Reversal / Void of Return | **Fixed** |
| RV-03 | 171 → 171 | Hardware/Software/Firmware versions are random 8-character values not declared as client inputs (3 `ready`) | Client configuration: mark as `awaiting_client_value` |
| RV-04 | 19 → 6 | Appended Table 005 placeholders with values that are not valid entry modes (e.g. `480`, `521` in TC-009969 / TC-009970; credit TC-009730 / TC-009731) | Generate Table 005 from the scenario |
| RV-05 | 6 → 6 | "Mail/Phone Authorization Only sent with entry mode 05/07/02/91/79/82 (not supported)" (TC-009408…9413). The premise is not located in ATL105; the chip variants also lack Seg 130 / Table 030. | Confirm the premise or retire |
| RV-06 | 7 → 7 | Variable Information Length negatives rewrite the EMV carrier's Table 005 to `000` (TC-009974…980) | Keep the scenario's entry mode |
| RV-07 | 22 → 22 | Operations: 5 `ready` cases without an asserted response code; 17 negatives whose trigger needs client/host set-up | Client data / assert the oracle |
| RV-09 | 3 → 3 | Magnetic-stripe carriers with entry `02` and expiry-only data (TC-010378, TC-010383, credit TC-009723) | Confirm the intended track data |
| RV-10 | 8 → 8 | Trailing fields of Seg 130 etc. claimed "omitted" but sent empty (e.g. TC-010408) | Confirm each layout's trailing-field rule |
| RV-11 | 166 → 173 | Credit negatives with FLAG-tier expected results ("declined (to confirm)"), including 10 new TOR "Sequence Number different" negatives | BUYPASS to confirm outcomes |
| RV-12 | 84 → 84 | Issuer-decline negatives need client decline cards | Client input |
| **RV-13** | (116 legs, unreported) → **130 legs / 106 cases** | Follow-ons (reversal, TOR, completion, cancellation, void, void of return) of **chip and unattended-CAT** originals leave out the original's Table 030, e.g. TC-008867. Every COF follow-on keeps it (67 legs). p.568: Table 030 is "Required for all EMV transactions". The follow-ons are sent as non-EMV Financial Transaction Requests. | BUYPASS/SME: do follow-ons of EMV originals count as EMV transactions for Table 030? Then make chip and COF follow-ons consistent. |

RV-08 (citations) is covered under CT-07 in §9.

---

## 9. Coverage and traceability

| ID | Gap | Evidence (27-11) |
|---|---|---|
| CT-01 | Acceptance not met | All builds CANDIDATE; root `TRACEABILITY.md` gate **FAIL**; the credit acceptance gates are not delivered |
| CT-02 | Unplanned scenarios / rules | Credit: 100 of 196 scenarios have cases; 96 are awaiting SME (unchanged). DE: **717** of 1,616 rules tested (24-11: 720); 15 scenarios without cases (24-11: 14). Operations: 66 of 82 rules tested. The credit coverage report shows 0 of 576 linked request rules "tested by own test case" (unchanged). |
| CT-03 | ATL105 behaviours with no test | The credit data has no entry mode 80 (chip fallback to swipe), 86 or 95, and no Table 031 `07` (only `12` and `00`) — unchanged |
| CT-04 | Client-flow report understates coverage | `client_flow_coverage.csv` marks **0 of 229** client items `covered`/`partial` (112 SME question, 66 not generated, 51 separate program — identical to 24-11), even for flows with matching tests (purchase reversal, TOR, partial approval) |
| CT-05 | Incomplete package | No credit `build_manifest.json`, `MANIFEST.json`, `DELIVERY_CONTRACT.md`, `coverage/` or `reports/`. `TRACEABILITY.md` refers 15 times to `coverage/composition_gaps.csv`, which is not delivered, so the orphan scenarios have no explanation. |
| CT-06 | Requirement catalogue incomplete | `requirements_scenarios/` still holds only BR-12B94100; the 1,018 DE/Operations cases reference BRs found only in the markdown traceability |
| CT-07 | Citations (observation, not a defect) | Credit: 5,186 of 5,188 `spec_basis` quotes located on the cited page. Operations: 937 of 947. **DE: 121 of 184** — 63 DE cases now cite synthesized text such as "Card Discretionary Block Data: AN max 51" or "Variable Information Indicator: AN max 3", which does not appear in ATL105 2026-4. |
| CT-08 | Traceability summary does not reconcile | 1,472 legs reported vs 2,290 listed (also in 24-11) |
| CT-09 | Lost negative | The DE scenario "Communications Test Request – Message fields" is now orphaned: its only case (24-11 TC-001520, `ready`, "Network Management Message differs from its fixed value 'COMMTEST'") was removed |
| CT-10 | Provenance | The DE build's parent `7eee4463ee` is not in the delivery; its manifest reports `reused 813` with 805 cases |
| CT-11 | Test-case documentation noise (Low) | 151 credit cases list the open item "AVS-mismatch test card/address." although they don't test AVS, e.g. plain happy path TC-008853 (24-11: 332) |
| CT-12 | Rule evidence | New field `rule_evidence`: 931 of 1,618 entries (57%) have route `unclear` |

### Test-population changes since 24-11 (credit)

**Removed (172) — mostly justified clean-up:**

- 61 generic "via the alternate path for X" cases, e.g. "Download Indicator", or "Sub Table 13 … debit only".
- 30 decision-table rows. These include the infeasible ones (offline PIN on non-chip entry, Track 1 on keyed), 15 "incremental = completion/incremental" rows and 8 "Variable Information Data Segment sent" rows. The producer records two kinds of reason in `test_case_skips.json`:
  - "intent out of scope — the test's own condition needs segment 104/108, which the spec does not send here" (63 skips);
  - `MERGED_DUPLICATE_WIRE` — the request equals an existing case, because the claimed condition is not on the wire. These merge notes label the kept happy path (e.g. TC-008940) with the dropped row's name, which is cosmetic.
- 32 happy-path duplicates ("with Terminal Capability Codes / Entry Mode Information", `[about …]` variants).
- 35 response-check duplicates.
- 14 credit negatives/boundaries that are covered in Data Element Validation. These include the 3 false-premise and 3 foreign-segment cases.

**Added (38):**

- 21 **3-step lifecycle flows** (Authorization Only → completion → reversal or (no response) TOR) across the entry modes.
- 10 TOR negatives "with Sequence Number different from the original".
- 4 COF / MOTO-COF happy paths.
- 3 "Transaction Attributes Segment returned" checks.

The new flows link correctly (sequence, terminal, PAN, entry mode, approval numbers, YYMM expiry). The only defects they inherit are DEF-13 (2 CAT flows) and RV-01 (no LDT on the completion).

**Data Element:** 7 duplicate "maximal field-inclusion profile" positives were removed for load/comm-test messages. Every message type keeps at least one positive. The COMMTEST negative was also removed (CT-09).

---

## 10. What passed

These independent checks found **no defects** on any applicable leg. They should be preserved:

**Integrity**
- All 2,290 test-data files and sidecars exist and parse, with no missing or orphan files and leg counts equal to step counts.
- 1,757 DE/Operations manifest files are hash-verified.

**Wire structure**
- Seg 100/111 lengths, Number of Segments and Segment Type are correct on every positive leg.
- Seg 130 length and EMV Chip Data Length are correct on every positive EMV leg, and **now also on mutated negatives**. All 250 credit Seg 130 lengths match; 224 of 226 Data Element lengths match, and the other 2 are the intended ±1 mutations.

**Follow-on linkage (all 506 credit follow-on legs)**
- Sequence Number, Terminal ID, PAN and entry mode (including 90 → 02) carry over correctly.
- Approval Numbers are present and runtime-linked.
- TOR amounts match the original.
- **Expiry is now YYMM after keyed/COF/fallback originals**, and equals the track expiry after reads.

**Field content**
- No Approval Number or Local Date/Time on any credit original; no Cash Amount on any credit leg; no fuel fields outside petroleum contexts.
- Table 005 matches the scenario on every positive original. Table 030 is present on EMV/COF originals. Table 031 is consistent per terminal.
- The Prompt Code transaction type matches the leg role and the attended/CAT context.

**EMV and sequencing**
- 9F02 equals the amount and 9C matches the transaction type on positive EMV legs; the card sequence number equals 5F34.
- No sequence number is reused by independent transactions on the same terminal.

**Oracles and totals**
- Partial-approval legs expect `F`; AVS cases expect `3`/`4`.
- Totals legs accept only the approved-totals codes `5/6/B/D/N/W` (E83 p.404-405).
- Totals Date `111111` is a valid read-only shift-totals code (§9.3.1.1 p.77).
- In 5 spot-checked flows the totals amounts match the flow (purchase → 1500/count 1; reversal, cancellation → 0), or are declared client values.

**Step preconditions (new contract field)**
- Correct on every follow-on except Void of Return (DEF-17): completion, cancellation and reversal = `approved`; TOR = `no_response`; partial flows = `partial`, matching the predecessor's expected outcome.

**Citations**
- 5,186 credit `spec_basis` quotes located verbatim.

"No finding" is not a certification. No host execution was performed, EMV cryptograms and PIN blocks were not validated, and client values remain outstanding (618 credit cases `needs_client_input`).

---

## 11. Recommended actions and exit criteria for the next drop

| Priority | Action | Closes |
|---|---|---|
| 1 | **Data Element composer** (no change since 24-11).<br>• Boundaries: always place the claimed value in the element's own layout; validate it against the element's value domain (no `000000` / `AAAA` fillers) and the MasterCard 7-digit limit; declare client-owned boundaries as awaited.<br>• Negatives: mutate only the target; recompute enclosing lengths from the bytes sent; build carriers from the scenario's valid positive (track data for reads, scenario card, App. T-conformant EMV additional data, no maximal-profile fields on MasterCard credit).<br>• Remove the vacuous negatives and generate TC-009986.<br>• Realise trailing omissions; merge mid-segment "omitted" cases into "sent empty". | DEF-01…04, 06, 07, 09, 11, 12, OBS-01 |
| 2 | **Credit context.** Derive 9F35/9F33 from the acceptance context. Copy the original's Table 030 to follow-ons. Write the 9F02 runtime link to the split-tender sidecar. | DEF-13, 14, 16 |
| 3 | **Step preconditions.** `void_return` → `requires_prior_outcome: approved`. Add the release check "runtime link from step N ⇒ prior outcome approved/partial". | DEF-17 |
| 4 | **Delivery completeness.** Ship the credit `build_manifest.json`, `MANIFEST.json`, `DELIVERY_CONTRACT.md`, `coverage/` (incl. `composition_gaps.csv`) and `reports/`. Fix the `TRACEABILITY.md` summary counts and the DE parent build. Add the DE/Operations BRs to `requirements_scenarios`. Correct `client_flow_coverage.csv`. | CT-04, 05, 06, 08, 10 |
| 5 | **Tooling.** Fix the Track 1 character rule, the inapplicable Totals parameter check and the dimension reading on Prompt Code mutations. Apply the MasterCard 7-digit check to Fuel and Tax amounts as well as Nonfuel. Resolve the 2 Operations High audit findings. | TL-01…03, TL-06, TL-07 |
| 6 | **Decisions and inputs.** BUYPASS/SME answers for RV-01, RV-05, RV-10, RV-11 and RV-13; client values for RV-03, RV-07, RV-12 and the awaited inputs. Re-generate the 63 DE citations from verbatim spec text. | RV items, CT-07 |

**Exit criteria**
- Zero High defects.
- `NEG-MULTI-FAULT` = 0, `BD-NOT-REALISED` = 0, `BD-INVALID-VALUE` = 0 and `FO-PRIOR-UNGUARDED` = 0 on re-running [validate_run.py](./MC_Credit_27-11_Validation_Evidence/validate_run.py).
- Producer acceptance gates true, or exclusions approved.
- All three packages delivered with manifest + contract.
- Review items dispositioned.
- Then client-value substitution and simulator execution.

---

## 12. Appendix A — Reproducing the validation

```powershell
$env:PYTHONIOENCODING = 'utf-8'
$ev   = 'C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\MC_Credit_27-11_Validation_Evidence'
$root = 'C:\Users\F5QGZOJ\Downloads\mastercard_credit_27-11'
$spec = 'C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\specifications\ATL105\docs\specs\extracted_text_new.txt'
python "$ev\inventory.py"      --root $root --prev 'C:\Users\F5QGZOJ\Downloads\run_set_24_11_mastercard' --subset 'C:\Users\F5QGZOJ\Downloads\27-11'
python "$ev\validate_run.py"   --root $root --spec $spec
python "$ev\build_register.py" --root $root
python "$ev\compare_runs.py"   --prev 'C:\Users\F5QGZOJ\Downloads\run_set_24_11_mastercard' --root $root --prev-evidence 'C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\MC_Credit_24-11_Validation_Evidence'
python "$ev\pass_stats.py"     --root $root --spec $spec
```

| Output | Content |
|---|---|
| `inventory.json` | Package inventory, reference integrity, manifest hash verification, traceability reconciliation, subset-folder comparison |
| `findings.csv` | One row per finding × leg. Severity DEFECT / REVIEW / NEG (the intended mutation of a negative) / INFO. |
| `case_disposition.csv` | FAIL / REVIEW / NO_FINDING for all 1,857 cases |
| `defect_register.csv`, `defect_summary.json` | One row per defect family × case; family totals |
| `case_mapping.csv` | 24-11 ↔ 27-11 case mapping (matched / removed / added) |
| `previous_defect_regression.csv`, `regression_summary.json` | Each 24-11 defect-register row re-evaluated: STILL_OPEN / FIXED / CHANGED / REMOVED |
| `pass_stats.json` | Follow-on and totals populations, sidecar substitutions, citation location rates |

## 13. Appendix B — Independent second review

A second reviewer re-checked eleven claims directly against the raw files (read-only) and the spec text.

| # | Claim | Verdict | Measured by the reviewer |
|---|---|---|---|
| 1 | DEF-05 fixed | **Confirmed** | All 181 follow-on legs (152 cases) with a keyed/COF/fallback root send YYMM; 24-11 had 159 MMYY copies. The p.95 list does not name Void of Merchandise Return (18 legs), so YYMM there is reasonable but not required. |
| 2 | DEF-08 fixed | **Confirmed** | Credit 250/250 Seg 130 lengths correct; DE 224/226, where the 2 others are the intended ±1 mutations. TC-009720 `0201` = 54 + 147 chip bytes. |
| 3 | DEF-17 (new) | **Confirmed** | 50 legs / 42 cases (18 positive, 24 negative). All are TT `U`, runtime-link the step-1 Approval Number, and have `any` with a null basis. Comparable follow-ons: reversal 57/57, MOTO reversal 14/14 and completion 114/114 are `approved`. No spec basis for `any`. |
| 4 | DEF-13 open | **Confirmed** | 53 legs / 51 cases; 9F35 = `22` with TT 4/5 and Table 030 `1000000007`. Caveat: the 9F35 coding comes from EMV, not ATL105 — added to §6. |
| 5 | DEF-14 open | **Confirmed** | 13 legs / 11 cases. The completions and MOTO reversals of the same originals keep `0102100004` — added to §6. |
| 6 | DEF-16 open | **Narrowed** | 9F02 is in the sidecar's `runtimeSubstitutions` but not in the executable `valueSubstitutions` — wording corrected. |
| 7 | DEF-01 open | **Confirmed** | 36 of 141 DE boundary cases (25 max-length, 6 range-max, 5 range-min). TC-009768 sends a purchase with every amount empty. |
| 8 | DEF-02 open | **Confirmed — undercounted** | 26 invalid boundary values: 11 reported + 14 fillers (Sequence `000000` ×5, Totals Date `000000` ×2, Host Discount Timestamp ×2, Currency `000` ×2, Card Table Type, Prompt Code Pending, Card Label) + LDT `0000000000` (already DEF-12). Re-verified against p.409, 419, 376, 473, 471, 475 and 372, then added to the validator. |
| 9 | DEF-04 open | **Narrowed** | True on the wire. All 9 vacuous negatives are self-blocked (`REJECTED_FINAL`) and TC-009986 is `blocked_no_test_data` — noted in §4 and §6. |
| 10 | DEF-06 open | **Confirmed (+3)** | 25 DE (entry 05 ×19, 91 ×6) + credit TC-009724. The 3 extra entry-`02` cases are already listed as RV-09. |
| 11 | Credit package has no manifest / contract / build manifest | **Confirmed** | Found only under the two sub-packages; the 24-11 root had all three. |

**Additional findings from the reviewer, now in this report:**

- Table 030 is dropped on 130 chip/CAT follow-on legs (RV-13).
- The producer verifier is inconsistent on 8-digit amounts (TL-07).
- Not a defect: the `++` / `+*` Terminal ID prefixes on TransArmor / CAPK loads follow E102 p.417.
