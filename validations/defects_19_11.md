# Mastercard Credit - 19-11 Defects Explained

## 1. Purpose and scope

This report explains the transaction, test-case and test-data findings in the supplied [defect demo sheet](<../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet 2.md>). It uses simple examples so that a BA, tester or developer can understand what is wrong, why it matters and what action is needed.

**Source run:** Mastercard Credit build `buypass-atl105-mastercard-credit-generated-42c2d5f6ba`; 1,623 cases and 2,010 test-data files. Although the source sheet calls its package “20-11,” it identifies the same 19-November build examined in the independent 19-11 report.

**Excluded at your request:** source items 5, 10, 16 and 26, which primarily concern terminal/device configuration, and item 34, which concerns citations. Their exclusion from this document does not mean they were fixed. The original source sheet is unchanged.

**Important:** The source sheet uses the word “defect” for confirmed errors, execution dependencies and SME questions. This report separates them:

- **Confirmed example:** the identified data or test contradicts a checked rule or its own objective.
- **Review:** the source raises a reasonable concern, but the applicable rule or actual execution must be confirmed.
- **Blocked/input:** data or a runtime action is needed before execution; a placeholder itself is not necessarily a defect.

Counts below are **source-sheet counts**, not independently confirmed defect totals. They overlap and must not be added together. For example, the source reports 122 cases under item 3; a narrower independent check confirmed 35 positive cases, while the rest need individual review. No host transaction was executed.

### Reading the examples

- **TC:** test case; what the test intends to prove.
- **TD:** test data; the message supplied to the execution tool.
- **Leg:** one request in a multi-step flow.
- **S100/S111/S130/S153:** ATL105 segment numbers.
- **COF:** credential on file; a card credential stored for later use.
- **TOR:** time-out reversal.
- **Oracle:** the expected result used to decide pass or fail.

## 2. At-a-glance list

| Source item | Topic | Source cases | Assessment |
|---:|---|---:|---|
| 1 | GST is named but not sent | 8 | Confirmed example |
| 2 | Table 001 is named but not sent | 8 | Confirmed example; applicability matters |
| 3 | Incorrect expiry representation on follow-ons | 122 | Confirmed subset; review remainder |
| 4 | Follow-on decline test awaits different card data | 48 | Review runtime binding |
| 6 | Negative has extra unintended violations | 8 | Confirmed examples |
| 7 | Read-card data contains only an expiry | 39 | Confirmed subset; review each leg |
| 8 | Totals do not reconcile with flow | 38 | Review each flow and host totals rules |
| 9 | Negative decline premise is unsupported | 21 | Review specific premise |
| 11 | TOR follows an expected response | 86 | Review timeout/harness design |
| 12 | COF subtable / entry-mode validator findings | 3 | Review; do not assume every flag is wrong data |
| 13 | Positive boundary is invalid or awaiting data | 2 | One confirmed, one blocked |
| 14 | E-commerce authentication data on POS | 8 | Confirmed examples; profile review |
| 15 | AVS data awaiting client input | 29 | Earlier missing-table issue corrected; blocked |
| 17 | Mail/phone completion transaction type | 10 | BUYPASS/SME question |
| 18 | Objective differs from transaction | 2 | Test description / classification issue |
| 19 | Network-token data and length | 65 | Input and framing review |
| 20 | Follow-on values supplied at runtime | 401 | Runtime dependency; not automatically a defect |
| 21 | Generated EMV chip data | 384 | Execution-input dependency |
| 22 | Segment 100 client values awaited | 163 | Blocked/input; not automatically a defect |
| 23 | COF expiry format | 172 | BUYPASS/SME question |
| 24 | S123 omission / EMV completion | 15 | BUYPASS/SME questions |
| 25 | Per-step response assertions | 256 | Review actual assertions and allowed sets |
| 27 | S111 value and lengths await data | 333 | Blocked/input and runtime dependency |
| 28 | Similar request for different tests | 124 | Review; not automatically duplicate |
| 29 | Issuer-decline trigger missing | 21 | Input/trigger required |
| 30 | Authorization-only totals bucket | 20 | BUYPASS/SME question |
| 31 | Negative return totals representation | 8 | BUYPASS/SME question |
| 32 | Host test has no TD file | 2 | Blocked, not executable |
| 33 | Fleet segment on credit test | 2 | Profile/applicability review |

---

## 3. Test objective and request do not match

### Item 1 - GST is claimed but not sent

**Example:** TC-075654 says it tests `Tax Type 1 = GST`; its request contains segments 100, 111 and 130 but no GST field.

**In simple terms:** The test says “check GST,” but the message does not contain GST. An approval proves only that the message was approved; it does not prove GST processing.

**Action:** If GST is in the approved merchant/product scope, include the appropriate tax and product data and assert the behavior. Segment 143 is conditional, so confirm applicability first. Otherwise, re-scope or withdraw the test. Recalculate affected counts and lengths.

**Done when:** The claimed value is present and asserted, or the case is explicitly excluded with a reason.

### Item 2 - Table 001 is claimed but absent

**Example:** TC-075656 says `Variable Information Indicator = 001`, but S111 contains tables 005, 031 and 030, not 001.

**Why it matters:** The test cannot demonstrate processing of Table 001 when it never sends that table.

**Action:** First confirm that Table 001's program/profile applies to this test. If it does, include a valid Table 001 and data; otherwise, move it to the correct program or exclude it. Do not insert an unrelated table merely to make the name match.

**Done when:** The claimed applicable table is present and asserted, or the case has a documented scope decision.

### Item 18 - Objective and transaction description differ

**Example:** TC-076723's objective says “Authorization Only,” while its name and request identify a **Mail/Phone Authorization Only**, transaction type `B`.

**Why it matters:** The request may be correct, but reports grouped by the generic objective can show misleading coverage.

**Action:** Make the objective, name, actual prompt and expected result consistently identify the transaction. Rebuild any affected coverage grouping.

**Done when:** A reviewer can identify the same transaction type in all four places.

---

## 4. Card data and follow-on matching

### Item 3 - Keyed-card expiry uses the wrong representation on listed follow-ons

**Example:** A keyed original has expiry `0928` = **September 2028** in MMYY. Its reversal sends `0928` again. The listed credit follow-on representation is YYMM, so the equivalent value is `2809`.

**Why it matters:** Interpreted as YYMM, `0928` has month `28`. The follow-on can be rejected or fail matching for an unintended reason.

**Scope:** ATL105's listed credit follow-ons include completions, purchase reversals, TORs and cancellations. Do not automatically extend this rule to every possible follow-on type or COF original. The independent review confirmed **35 positive cases** under a conservative manual/fallback scope; the source sheet's 122 cases are a wider review population.

**Action:** Store the expiry as a date and render it according to the original/follow-on role. Check that the date remains the same, not just that the four characters differ.

**Done when:** For applicable legs, `0928` -> `2809`, `0131` -> `3101`, and the account/date still match the original.

### Item 4 - Follow-on decline case waits for another card only in the follow-on

**Example:** TC-075685 has a concrete original card and an `<AWAITING:AccountNumber>` instruction on the reversal leg.

**Why it matters:** A follow-on is normally matched to the original. If the harness substitutes an unrelated card only in step 2, a rejection may be caused by a mismatch rather than the intended issuer decline.

**Action:** Confirm the substitution contract. Keep the matching credential and obtain the desired decline through an agreed simulator/issuer condition. Do not assume the placeholder necessarily resolves to a different card without checking the harness.

**Done when:** The actual runtime card matches the original and the decline trigger is independently defined.

### Item 7 - Chip/stripe read contains only expiry data

**Example:** TC-077186 uses a chip-read scenario but its S100 card-data field has only `0427`.

**Why it matters:** On an original read-card request, the applicable card-read representation is more than a manually keyed expiry. A negative case targeting a different field can fail for this extra card-data problem instead.

**Action:** Use valid card/track-equivalent data appropriate to the read mode and profile. If the test is meant to be manual entry, change the scenario and entry mode consistently.

**Done when:** The request represents the stated read mode, except where that precise card-data field is the deliberate negative mutation.

### Item 23 - COF expiry format requires confirmation

**Example:** TC-076423 sends `0929` with entry mode `10`, meaning stored credentials.

**What is known:** ATL105 specifies MMYY for manually entered cards and YYMM for its listed credit follow-ons. Entry mode `10` is a stored-credential mode, not necessarily manual entry.

**Open question:** Which expiry representation does BUYPASS require for a **new independent COF purchase/authorization** under the selected profile?

**Action:** Ask BUYPASS/SME for the original-COF rule and a certified example. Apply the documented YYMM rule separately to applicable follow-ons.

**Done when:** The response is documented and each affected original and follow-on is checked by role. Do not call all 172 review cases confirmed defects.

---

## 5. Negative tests and boundary tests

### Item 6 - A negative request breaks more than its intended rule

**Example:** TC-077186 deliberately tests EMV Chip Data Length, but the enclosing S130 length is also inconsistent. TC-077181 is flagged for additional COF table omissions.

**Why it matters:** If the host rejects a request with two faults, the test cannot show which fault caused the rejection.

**Action:** Start with a valid carrier request, apply the intended mutation, and recompute unrelated lengths. For COF, verify the correct required subtables for the actual profile.

**Done when:** Only the intended rule is invalid, or the case explicitly documents and asserts a multi-fault objective.

### Item 9 - The claimed decline rule is not established

**Example:** TC-075650 says Payment Tender Type is sent where the specification forbids it and expects a decline. The source review could not establish the claimed rule in the cited context.

**Why it matters:** A host may approve, ignore the field or reject a different problem. Without a supported premise, a decline is not a reliable expected result.

**Action:** Identify the applicable message format, segment and merchant profile. Keep the negative only if the specific prohibition and expected behavior are supported; otherwise re-scope or withdraw it.

**Done when:** The intended violation and oracle are independently supported. Conditional does not automatically mean prohibited everywhere.

### Item 13 - Positive boundary is invalid or not yet supplied

**Example 1:** TC-077218 says Information Byte at its one-character limit should be accepted but sends `A`; `A` is not a documented valid code.

**Example 2:** TC-077206 awaits an encrypted PIN block for a maximum-length test. The placeholder is an instruction, not a 36-byte encrypted value.

**Action:** For the first case, use a valid code at the boundary. For the PIN case, obtain an approved test value and verify its actual encoded length and applicable composition. Do not count the placeholder's text length as field data.

**Done when:** The actual executable value is both valid and at the claimed boundary, or the case is formally excluded.

### Item 29 - Decline test needs a real trigger

**Example:** The source sheet identifies a decline/approval pair whose requests are effectively the same apart from sequence data; the decline case lists a trigger as an open item.

**Why it matters:** The same request does not deterministically produce both approval and decline unless the card, issuer simulator or other controlled condition differs.

**Action:** Supply and document the specific decline card or simulator rule. Keep the test blocked until the trigger is available. The trigger may be external; the request need not always look different.

**Done when:** The setup reproducibly generates the intended decline and the expected response is asserted.

---

## 6. Multi-leg flows, TOR and expected results

### Item 11 - TOR after a response is expected

**Example:** TC-075667 expects an approval for the original request but also sends a TOR; the cited artifact does not show a no-response harness directive.

**Why it matters:** A TOR handles no valid response, a timeout or another applicable recovery condition. A normal received approval by itself is not evidence that a timeout occurred.

**Action:** Define what the device receives and when: for example, the host approves but the response is suppressed or arrives too late. Distinguish the host's internal outcome from what the device observes.

**Done when:** The fault injection, timing, same-device ordering and expected TOR handling are executable and asserted. A null harness field alone does not prove that no external fault injection exists.

### Item 17 - Mail/phone authorization completion type

**Example:** TC-076725 completes a mail/phone authorization using transaction type `6` with the original approval number.

**Why it matters:** The available generic text does not unambiguously establish the completion prompt for every MOTO profile.

**Action:** Obtain the BUYPASS-approved prompt and sample message for this profile. Keep the case under review until confirmed; do not substitute `0` or `6` merely by assumption.

**Done when:** The transaction type and matching fields are confirmed and the case asserts the resulting outcome.

### Item 20 - Follow-on values are runtime instructions

**Example:** A reversal TD contains `<ApprovalNumber from step 1 response>`.

**Why it matters:** This is a useful design-time binding, but it is not the literal value to send to BUYPASS. Sending the instruction text would be invalid.

**Action:** The harness must read the real prior response, substitute the value, and recalculate affected encoded lengths. Preserve the proper original account, sequence and approval linkage.

**Done when:** A runtime replay shows the actual substituted request and correct lengths. A placeholder with a valid implemented binding is **not itself a defect**.

### Item 24 - Two separate questions: token omission and EMV completion

1. **S123 omission:** TC-077181 expects a decline for omitting tokenization data. Confirm that the test actually satisfies the condition that makes S123 required; ordinary clear-card data alone does not establish that condition.
2. **EMV completion:** TC-076597 starts with EMV authorization and completes without S130. ATL105 explicitly says EMV data is not required for reversals, but that statement alone does not settle this completion. Obtain a certified BUYPASS completion example.

**Done when:** Each case uses the correct profile and a source-backed, executable expectation. Different request envelopes across legs are not automatically a defect.

### Item 25 - Expected response for each leg needs review

**Example:** The source sheet flags some step-level responses as absent or allowing more than one code.

**Why it matters:** Every meaningful leg needs a usable pass/fail condition. However, multiple acceptable values can be legitimate, and an overall `INFER` value with an explicit allowed set is not the same as no oracle.

**Action:** Inspect the leg expectation, overall response and response-field assertions together. Define exact code or justified allowed set, plus important fields and timeout/no-response behavior.

**Done when:** The test can determine pass/fail for every step without contradicting the selected transaction.

---

## 7. Totals and financial reconciliation

### Item 8 - Totals may not match the earlier transactions

**Example:** TC-076597 is authorization -> completion -> totals. The totals request shows count `00001` and zero card amount/grand total, although the completion amount is `1500` minor units.

**Why it matters:** A syntactically valid totals message can still describe the wrong financial state.

**Action:** Establish starting totals, approval/decline results, reversals, any prior transactions and the host's bucket rules. Compute the expected count and amount from actual outcomes—not simply the intended steps.

**Done when:** Captured transactions and totals reconcile against the approved starting state and host response. Do not assume every zero-amount example has the same root cause.

### Item 30 - Authorization-only bucket after completion

**Example:** TC-076597 has an authorization followed by completion, then a totals request with a `CC` bucket.

**Question:** Should the earlier authorization remain in the `AO` preauthorization bucket once completed, or be removed/updated?

**Action:** Obtain BUYPASS reconciliation rules for the specific state and compare actual terminal and host totals.

**Done when:** The expected AO/CC bucket state is documented and asserted. Missing AO is not automatically a proven defect.

### Item 31 - Return with a negative net amount

**Example:** TC-076780 has a merchandise return followed by a totals request with zero amount.

**Question:** How does the selected totals profile encode a net negative amount when the amount field is unsigned?

**Action:** Obtain the approved BUYPASS representation and starting-balance example; do not invent a minus sign or assume zero is correct.

**Done when:** A return-only and a mixed sale/return example reconcile with host totals.

---

## 8. Program, entry-mode and token applicability

### Item 12 - COF subtable and entry-mode flags

**Example:** TC-076423 contains tables 032, 049 and 056, but the source validator flags the required **subtable** inside Table 049. A table being present does not prove every required subtable/value is present.

The same source item flags Table 005 value `021` in TC-077185. `02` is a defined partial-track entry mode, so it is **not universally an invalid code**. Whether it conflicts with the specific original/follow-on scenario requires checking the actual role.

**Action:** Parse the COF subtables and validate their values against the actual transaction initiator/profile. Separately compare entry mode with the scenario and leg role.

**Done when:** Required COF indicators are present with applicable values, and any `021` issue is supported by the actual scenario—not merely the numeric code.

### Item 14 - 3-D Secure information on a physical POS transaction

**Example:** TC-075618 sends Table 048 Program Protocol `1` on a chip/POS purchase.

**Why it matters:** The documented Program Protocol field is for e-commerce 3-D Secure authentication. A card-present purchase approval does not demonstrate that e-commerce authentication was processed.

**Action:** Confirm the enabled profile with BUYPASS. Move the test to an appropriate e-commerce scenario or explicitly validate the permitted POS behavior.

**Done when:** The profile and authentication preconditions are valid and the test checks more than generic approval.

### Item 19 - Network-token data is provisional

**Example:** TC-076658 includes S153 with `SegmentLengthIndicator = 051` and a generated token-data composite.

**Questions:** Is the token actually provisioned and authorized for this merchant? Does the token/PAN indicator match the selected profile? Does the certified serializer count separators correctly?

**Important correction:** The required S153 length field **is present**, under the name `SegmentLengthIndicator`. Do not report it as missing. Indicator interpretation and exact encoded length require profile/serializer evidence.

**Action:** Obtain a supported test-token profile, validate the indicator and token/expiry pairing, and serialize a certified example. Do not claim a generated token was necessarily accepted or rejected without execution.

**Done when:** The test uses valid profile data and the actual encoded segment is verified.

### Item 33 - Fleet segment in a credit case

**Example:** TC-077203 includes Fleet S101 in a Mastercard Credit scenario.

**Why it matters:** ATL105 describes S101 as fleet-specific data sent when the transaction requires fleet data. Being present in the overall specification does not make it applicable to every standard credit request.

**Action:** Confirm the selected card/merchant/product profile. Move the case to the appropriate fleet profile or remove the segment if the approved credit scenario does not require it.

**Done when:** Segment applicability and the case's expected behavior agree with the approved profile.

---

## 9. Inputs and runtime dependencies

These are not automatically defects in a design-time JSON file. They become blockers when the harness cannot replace the placeholder with valid data before execution.

### Item 15 - AVS data still needed

**Example:** TC-075657 and TC-075699 now include Table 003 but await client address/card data. The earlier **missing-table** symptom is corrected in these examples.

**Action:** Obtain the applicable test address and card, populate the table, recompute its length and S111 length, and assert the AVS result as well as the response code.

**Done when:** A valid profile-specific AVS transaction can be executed and checked.

### Item 21 - EMV chip values are generated

**Example:** The source sheet identifies generated cryptogram, counters and terminal-result values in S130.

**Why it matters:** Format-correct hex does not prove the values came from the card/terminal interface or will be accepted by an issuer.

**Action:** Use a certified test card or approved simulator/kernel output for execution. Validate the applicable checksum and actual card-to-terminal data without exposing sensitive values in the report.

**Done when:** The supplied runtime data is valid for the test environment; static placeholder inspection alone is not cryptographic validation.

### Item 22 - S100 values await the client

**Example:** A TD contains `<AWAITING:AccountNumber>` or `<AWAITING:EncryptedPINBlockData>`.

**Action:** Obtain the required test value, substitute it securely, validate the relationship to the other legs and recalculate encoded lengths.

**Done when:** No unresolved placeholder is transmitted. A case that correctly declares this blocker is not automatically a defective case.

### Item 27 - S111 table data and lengths await input

**Example:** TC-075601 has an awaited value for Table 001; its final table and segment lengths depend on the supplied data.

**Action:** First establish whether Table 001 applies to the selected program. If applicable, populate the data and recompute the table length and S111 length at encoding time.

**Done when:** Actual encoded lengths match actual transmitted data after substitution.

### Item 32 - No TD file for a host test

**Example:** TC-077179 has no `test_data_file` and is marked `blocked_no_test_data`.

**Action:** Determine the missing prerequisite, generate the request when the input is available, and validate it before changing readiness.

**Done when:** A valid TD file and execution prerequisites exist. The blocked status accurately communicates that the current case cannot run.

---

## 10. Similar test requests

### Item 28 - Same host message, different test

**Example:** The source compares TC-075810 and TC-075801 and reports that their requests are the same apart from sequence data.

**Why it matters:** If both cases assert exactly the same host behavior, they may be redundant. But the intended difference may be a terminal action, response, device state or precondition that is not visible in the request.

**Action:** Compare objective, preconditions, device actions and assertions—not just JSON bytes. Consolidate only if those are genuinely equivalent and required coverage is preserved.

**Done when:** Each retained case has a distinct, observable purpose, or the duplicate is removed with a traceable replacement.

---

## 11. Additional findings from the independent 19-11 review

These were not separate numbered rows in the source sheet but are directly relevant to the same corpus:

1. **Partial approval oracle:** 18 split-tender cases describe the first card as partially approved but expect code `0` on that leg. ATL105 defines partial approval as `F`. Assert `F` and the approved amount before calculating the remainder.
2. **Table 030 absent:** 176 cases have at least one original/independent request in the conservative checked population without the required POS Condition Code table for its applicable EMV/mobile/COF context. Follow-on-only candidates were not included in that confirmed count.
3. **MOTO/COF context mismatch:** Five positive cases have a follow-on condition-code presentation differing from their declared mail/phone context; regenerate using the correct profile.

The [independent confirmed-findings CSV](ATL105_19-11_Validation_Evidence/confirmed_findings.csv) identifies affected cases and data files. See the [full independent report](ATL105_19-11_DETAILED_VALIDATION_AND_DEFECT_REPORT.md) for rule-specific detail, BR coverage and historical regression.

## 12. Recommended order of action

1. **Fix incorrect test objectives and payloads:** items 1, 2, 3, 6, 7 and 13, plus the partial-approval oracle and required Table 030 cases.
2. **Make negative and multi-leg tests executable:** define matching credentials, decline triggers, timeout injection, per-leg assertions and runtime length recalculation.
3. **Resolve profile questions:** COF expiry, MOTO completion, EMV completion, tokenization and program applicability with BUYPASS/SME.
4. **Supply approved test data:** AVS, cards, PIN/EMV and token data; keep cases blocked until available.
5. **Reconcile totals and review duplication:** use actual starting/ending state and observable test objectives.
6. **Regenerate and retest:** validate the complete requests and actual serialized runtime messages. A static pass is not host execution.

**Overall:** There are real test-design and data problems to correct, but not every entry in the original sheet is a confirmed defect. The counts in the source are review populations and overlap.
