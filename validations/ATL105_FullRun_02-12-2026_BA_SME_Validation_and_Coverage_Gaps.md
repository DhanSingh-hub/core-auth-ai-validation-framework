# ATL105 Full Run: BA Handoff — SME Validation and Coverage Gaps

**Source:** [ATL105_FullRun_02-12-2026_All_BR_Defect_Summary.md](./ATL105_FullRun_02-12-2026_All_BR_Defect_Summary.md)  
**Spec basis:** ATL105 2026-4, as cited in the source report  
**Scope:** 99 network BRs plus shared sections BRDE and BROP.

## How to use this handoff

This is a focused extraction of the source report’s **Open item** and **Coverage gap** rows, grouped by BR. It is intended for BA/SME routing; it does not re-state the report’s test-data defects, test-design defects, or execution-readiness rows. `S.No` values are the original report row numbers. The scope line gives the affected test-case/scenario count where the source provides one; the details retain the question, evidence, and suggested action from the report.

- **Open-item / validation rows:** 359
- **Coverage-gap rows:** 234
- **BR sections included:** 101

For each item, please record the decision, decision owner, date, rationale/spec reference, and whether the test cases should be updated, added, or formally excluded.

## BR-by-BR handoff

### BR1 — American Express Credit

**Source S.No range:** 1-9 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 5 — waiting for client value (placeholder terminal)

**Scope:** **808 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**808 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `VZ15598162001`, `JX41894821002`, `KC47645707001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 6 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 7 — needs SME confirmation (spec conflict)

**Scope:** **135 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR converts MMYY to YYMM.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **135 TCs**; follow-ons that keep MMYY: **0 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 8 — needs SME confirmation (tokenization)

**Scope:** **91 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**91 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 2 — Coverage gap (scenarios deferred)

**Scope:** **96 scenarios with no TCs** (no TD files exist)

**96 of 182 planned scenarios (52%) produced no test cases.**

Source: `american_express_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `GENERAL_RETAIL-UNATTENDED` (10), `HOSPITALITY-UNATTENDED` (10), `SUPERMARKET-ATTENDED` (28), `SUPERMARKET-UNATTENDED` (10), `UTILITIES-ATTENDED` (28), `UTILITIES-UNATTENDED` (10).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 3 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 73 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 4 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 811 TCs** (rules only checked inside happy paths)

**None of the 497 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **497**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **497**; negative share 0.337.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR2 — Visa Credit

**Source S.No range:** 10-17 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 13 — waiting for client value (placeholder terminal)

**Scope:** **843 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**843 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `VZ15598162001`, `JX41894821002`, `KC47645707001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 14 — waiting for client value (test-card data)

**Scope:** **2 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (2).

**Effect:** 2 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 15 — needs SME confirmation (spec conflict)

**Scope:** **135 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR converts MMYY to YYMM.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **135 TCs**; follow-ons that keep MMYY: **0 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 16 — needs SME confirmation (tokenization)

**Scope:** **95 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**95 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 10 — Coverage gap (scenarios deferred)

**Scope:** **96 scenarios with no TCs** (no TD files exist)

**96 of 196 planned scenarios (48%) produced no test cases.**

Source: `visa_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `GENERAL_RETAIL-UNATTENDED` (10), `HOSPITALITY-UNATTENDED` (10), `SUPERMARKET-ATTENDED` (28), `SUPERMARKET-UNATTENDED` (10), `UTILITIES-ATTENDED` (28), `UTILITIES-UNATTENDED` (10).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 11 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 77 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 12 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 844 TCs** (rules only checked inside happy paths)

**None of the 605 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **605**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **605**; negative share 0.318.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR3 — MasterCard Credit

**Source S.No range:** 18-27 · **Open items:** 5 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 22 — needs SME confirmation (recommended table)

**Scope:** **298 TCs**

**MasterCard/Maestro follow-ons mostly do not send the Transaction Link Identifier (Table 072).**

**Appendix I Table 072** (p.627-628): *"Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the value and send in request for subsequent transactions."*

298 TCs have follow-on legs without Table 072 (and 125 TCs with TOR legs without it); 7 follow-on legs do send it. The spec says *should*, so it is not a hard rule.

**Action:** SME to confirm whether Table 072 is expected on every MasterCard/Maestro follow-on; if yes, send it as a runtime-linked value.

##### [ ] S.No 23 — waiting for client value (placeholder terminal)

**Scope:** **838 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**838 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `VZ15598162001`, `JX41894821002`, `KC47645707001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 24 — waiting for client value (test-card data)

**Scope:** **2 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (2).

**Effect:** 2 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 25 — needs SME confirmation (spec conflict)

**Scope:** **137 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR converts MMYY to YYMM.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **137 TCs**; follow-ons that keep MMYY: **0 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 26 — needs SME confirmation (tokenization)

**Scope:** **95 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**95 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 19 — Coverage gap (scenarios deferred)

**Scope:** **96 scenarios with no TCs** (no TD files exist)

**96 of 196 planned scenarios (48%) produced no test cases.**

Source: `mastercard_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `GENERAL_RETAIL-UNATTENDED` (10), `HOSPITALITY-UNATTENDED` (10), `SUPERMARKET-ATTENDED` (28), `SUPERMARKET-UNATTENDED` (10), `UTILITIES-ATTENDED` (28), `UTILITIES-UNATTENDED` (10).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 20 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 76 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 21 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 839 TCs** (rules only checked inside happy paths)

**None of the 576 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **576**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **576**; negative share 0.321.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR4 — MasterCard Fleet

**Source S.No range:** 28-39 · **Open items:** 6 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 33 — needs SME confirmation (recommended table)

**Scope:** **138 TCs**

**MasterCard/Maestro follow-ons mostly do not send the Transaction Link Identifier (Table 072).**

**Appendix I Table 072** (p.627-628): *"Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the value and send in request for subsequent transactions."*

138 TCs have follow-on legs without Table 072 (and 72 TCs with TOR legs without it); 3 follow-on legs do send it. The spec says *should*, so it is not a hard rule.

**Action:** SME to confirm whether Table 072 is expected on every MasterCard/Maestro follow-on; if yes, send it as a runtime-linked value.

##### [ ] S.No 34 — waiting for client value (placeholder terminal)

**Scope:** **556 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**556 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `VZ15598162001`, `KC47645707001`, `JX41894821002`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 35 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (3).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 36 — needs SME confirmation (spec conflict)

**Scope:** **66 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR keeps MMYY.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **0 TCs**; follow-ons that keep MMYY: **66 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 37 — external specification (Petroleum spec)

**Scope:** **All 559 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 38 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 30 — Coverage gap (scenarios deferred)

**Scope:** **113 scenarios with no TCs** (no TD files exist)

**113 of 201 planned scenarios (56%) produced no test cases.**

Source: `mastercard_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `GENERAL_RETAIL-UNATTENDED` (10), `HOSPITALITY-UNATTENDED` (10), `MAIL_ORDER-ATTENDED` (21), `MAIL_ORDER-UNATTENDED` (10), `SUPERMARKET-ATTENDED` (21), `SUPERMARKET-UNATTENDED` (10), `UTILITIES-ATTENDED` (21), `UTILITIES-UNATTENDED` (10).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 31 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 56 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 32 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 559 TCs** (rules only checked inside happy paths)

**None of the 793 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **793**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **793**; negative share 0.259.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR5 — Discover Network Credit

**Source S.No range:** 40-50 · **Open items:** 5 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 45 — waiting for client value (placeholder terminal)

**Scope:** **817 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**817 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `VZ15598162001`, `JX41894821002`, `KC47645707001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 46 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 47 — needs SME / client (EMV AID pending)

**Scope:** **244 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for Discover Network Credit.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **244 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for DISCOVER_NETWORK CREDIT pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 48 — needs SME confirmation (spec conflict)

**Scope:** **135 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR converts MMYY to YYMM.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **135 TCs**; follow-ons that keep MMYY: **0 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 49 — needs SME confirmation (tokenization)

**Scope:** **93 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**93 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 42 — Coverage gap (scenarios deferred)

**Scope:** **96 scenarios with no TCs** (no TD files exist)

**96 of 182 planned scenarios (52%) produced no test cases.**

Source: `discover_network_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `GENERAL_RETAIL-UNATTENDED` (10), `HOSPITALITY-UNATTENDED` (10), `SUPERMARKET-ATTENDED` (28), `SUPERMARKET-UNATTENDED` (10), `UTILITIES-ATTENDED` (28), `UTILITIES-UNATTENDED` (10).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 43 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 74 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 44 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 820 TCs** (rules only checked inside happy paths)

**None of the 548 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **548**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **548**; negative share 0.335.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR6 — Valero Fleet

**Source S.No range:** 51-59 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 55 — waiting for client value (placeholder terminal)

**Scope:** **376 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**376 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 56 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (2).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 57 — external specification (Petroleum spec)

**Scope:** **All 378 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 58 — needs SME confirmation (tokenization)

**Scope:** **63 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**63 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 53 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 93 planned scenarios (48%) produced no test cases.**

Source: `valero_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 54 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 378 TCs** (rules only checked inside happy paths)

**None of the 417 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **417**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **417**; negative share 0.312.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR7 — Valero Proprietary

**Source S.No range:** 60-67 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 64 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 65 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 66 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 62 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `valero_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 63 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR8 — PULSE Debit

**Source S.No range:** 68-76 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 72 — waiting for client value (placeholder terminal)

**Scope:** **409 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**409 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 73 — waiting for client value (test-card data)

**Scope:** **411 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (664), *Card Discretionary Block Data* (409), *Encrypted PIN Block Data* (408).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 411 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 74 — needs SME / client (EMV AID pending)

**Scope:** **168 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for PULSE Debit.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **168 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for PULSE DEBIT pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 75 — needs SME confirmation (tokenization)

**Scope:** **61 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**61 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 69 — Coverage gap (scenarios deferred)

**Scope:** **72 scenarios with no TCs** (no TD files exist)

**72 of 132 planned scenarios (54%) produced no test cases.**

Source: `pulse_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (24), `SUPERMARKET-ATTENDED` (24), `UTILITIES-ATTENDED` (24).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 70 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `86`, `95`

**Appendix J entry modes `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*.

Entry modes seen in positives: `02`, `05`, `07`, `80`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 71 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 412 TCs** (rules only checked inside happy paths)

**None of the 402 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **402**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **402**; negative share 0.282.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR9 — PULSE PINless POS Debit

**Source S.No range:** 77-92 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 88 — waiting for client value (placeholder terminal)

**Scope:** **279 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**279 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 89 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 90 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 91 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 85 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `pulse_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 86 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 31 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 87 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 280 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.207.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR10 — STAR Debit

**Source S.No range:** 93-103 · **Open items:** 6 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 97 — waiting for client value (placeholder terminal)

**Scope:** **444 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**444 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 98 — waiting for client value (test-card data)

**Scope:** **446 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (714), *Card Discretionary Block Data* (443), *Encrypted PIN Block Data* (443).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 446 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 99 — needs SME / client (EMV AID pending)

**Scope:** **171 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for STAR Debit.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **171 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for STAR DEBIT pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 100 — needs SME confirmation (spec conflict)

**Scope:** **13 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR converts MMYY to YYMM.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **13 TCs**; follow-ons that keep MMYY: **0 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 101 — needs SME confirmation (COF applicability)

**Scope:** **37 TCs**

**POS Entry Mode 10 (Credential on File) used for Debit / Star.**

Appendix J footnote 2 names only Visa, MasterCard, Discover and Amex credit for entry mode `10`; for this card the spec is not explicit (MasterCard Fleet is credit-regulated per §10.1.8; Element 12 (p.372) names Accel and STAR credential-on-file payments).

**37 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 102 — needs SME confirmation (tokenization)

**Scope:** **60 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**60 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 94 — Coverage gap (scenarios deferred)

**Scope:** **72 scenarios with no TCs** (no TD files exist)

**72 of 133 planned scenarios (54%) produced no test cases.**

Source: `star_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (24), `SUPERMARKET-ATTENDED` (24), `UTILITIES-ATTENDED` (24).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 95 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `86`, `95`

**Appendix J entry modes `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*.

Entry modes seen in positives: `02`, `05`, `07`, `10`, `80`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 96 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 447 TCs** (rules only checked inside happy paths)

**None of the 436 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **436**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **436**; negative share 0.286.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR11 — STAR PINless POS Debit

**Source S.No range:** 104-119 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 115 — waiting for client value (placeholder terminal)

**Scope:** **279 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**279 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 116 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 117 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 118 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 112 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `star_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 113 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 31 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 114 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 280 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.207.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR12 — Certegy Check

**Source S.No range:** 120-131 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 128 — waiting for client value (placeholder terminal)

**Scope:** **176 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**176 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `QU36070249001`, `PW50070866001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 129 — waiting for client value (test-card data)

**Scope:** **176 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (176), *Card Discretionary Block Data* (171).

**Effect:** 176 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 130 — needs SME confirmation (tokenization)

**Scope:** **18 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**18 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 126 — Coverage gap (scenarios deferred)

**Scope:** **21 scenarios with no TCs** (no TD files exist)

**21 of 50 planned scenarios (42%) produced no test cases.**

Source: `certegy_check\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (7), `SUPERMARKET-ATTENDED` (7), `UTILITIES-ATTENDED` (7).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 127 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 177 TCs** (rules only checked inside happy paths)

**None of the 356 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **356**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **356**; negative share 0.073.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR13 — ECA/ TeleCheck Service Check

**Source S.No range:** 132-144 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 141 — waiting for client value (placeholder terminal)

**Scope:** **177 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**177 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `QU36070249001`, `PW50070866001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 142 — waiting for client value (test-card data)

**Scope:** **177 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (177), *Card Discretionary Block Data* (172).

**Effect:** 177 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 143 — spec conflict (segment maximum)

**Scope:** **120 TCs**

**Segment 111 length 026 in an ECA/TeleCheck request.**

§11.3.1 (p.177) gives Segment 111 in an ECA/TeleCheck request a maximum length of **20**, but Tables 005 and 031 - both *"must be populated for all transactions"* (Appendix I p.555/569) - already need 26.

**120 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 139 — Coverage gap (scenarios deferred)

**Scope:** **21 scenarios with no TCs** (no TD files exist)

**21 of 50 planned scenarios (42%) produced no test cases.**

Source: `eca_telecheck_service_check\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (7), `SUPERMARKET-ATTENDED` (7), `UTILITIES-ATTENDED` (7).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 140 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 178 TCs** (rules only checked inside happy paths)

**None of the 352 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **352**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **352**; negative share 0.067.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR14 — Moneris (Canada) Credit

**Source S.No range:** 145-151 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 147 — waiting for client value (placeholder terminal)

**Scope:** **475 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**475 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `VZ15598162001`, `KC47645707001`, `JX41894821002`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 148 — waiting for client value (test-card data)

**Scope:** **476 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (791).

**Effect:** 476 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 149 — needs SME confirmation (spec conflict)

**Scope:** **84 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR does both.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **3 TCs**; follow-ons that keep MMYY: **81 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 150 — needs SME confirmation (tokenization)

**Scope:** **93 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**93 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 145 — Coverage gap (scenarios deferred)

**Scope:** **64 scenarios with no TCs** (no TD files exist)

**64 of 120 planned scenarios (53%) produced no test cases.**

Source: `moneris_canada_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `GENERAL_RETAIL-UNATTENDED` (6), `HOSPITALITY-UNATTENDED` (6), `SUPERMARKET-ATTENDED` (20), `SUPERMARKET-UNATTENDED` (6), `UTILITIES-ATTENDED` (20), `UTILITIES-UNATTENDED` (6).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 146 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 476 TCs** (rules only checked inside happy paths)

**None of the 240 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **240**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **240**; negative share 0.353.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR15 — BUYPASS Fleet

**Source S.No range:** 152-160 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 156 — waiting for client value (placeholder terminal)

**Scope:** **378 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**378 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 157 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (2).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 158 — external specification (Petroleum spec)

**Scope:** **All 380 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 159 — needs SME confirmation (tokenization)

**Scope:** **63 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**63 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 154 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 93 planned scenarios (48%) produced no test cases.**

Source: `buypass_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 155 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 380 TCs** (rules only checked inside happy paths)

**None of the 519 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **519**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **519**; negative share 0.308.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR16 — Fleetcor2 Fleet

**Source S.No range:** 161-169 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 165 — waiting for client value (placeholder terminal)

**Scope:** **376 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**376 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 166 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (2).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 167 — external specification (Petroleum spec)

**Scope:** **All 378 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 168 — needs SME confirmation (tokenization)

**Scope:** **63 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**63 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 163 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 93 planned scenarios (48%) produced no test cases.**

Source: `fleetcor2_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 164 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 378 TCs** (rules only checked inside happy paths)

**None of the 417 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **417**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **417**; negative share 0.312.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR17 — InComm Stored Value

**Source S.No range:** 170-182 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 179 — waiting for client value (placeholder terminal)

**Scope:** **553 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**553 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 180 — waiting for client value (test-card data)

**Scope:** **553 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (830), *Card Discretionary Block Data* (551).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 553 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 181 — needs SME confirmation (tokenization)

**Scope:** **66 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**66 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 177 — Coverage gap (scenarios deferred)

**Scope:** **174 scenarios with no TCs** (no TD files exist)

**174 of 284 planned scenarios (61%) produced no test cases.**

Source: `incomm_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (58), `SUPERMARKET-ATTENDED` (58), `UTILITIES-ATTENDED` (58).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 178 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 555 TCs** (rules only checked inside happy paths)

**None of the 463 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **463**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **463**; negative share 0.231.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR18 — Safeway Stored Value

**Source S.No range:** 183-195 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 192 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 193 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 194 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 190 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `safeway_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 191 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 452 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **452**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **452**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR19 — Accel Debit

**Source S.No range:** 196-206 · **Open items:** 6 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 200 — waiting for client value (placeholder terminal)

**Scope:** **443 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**443 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 201 — waiting for client value (test-card data)

**Scope:** **445 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (713), *Card Discretionary Block Data* (442), *Encrypted PIN Block Data* (442).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 445 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 202 — needs SME / client (EMV AID pending)

**Scope:** **171 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for Accel Debit.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **171 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for ACCEL DEBIT pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 203 — needs SME confirmation (spec conflict)

**Scope:** **13 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR converts MMYY to YYMM.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **13 TCs**; follow-ons that keep MMYY: **0 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 204 — needs SME confirmation (COF applicability)

**Scope:** **36 TCs**

**POS Entry Mode 10 (Credential on File) used for Debit / Accel.**

Appendix J footnote 2 names only Visa, MasterCard, Discover and Amex credit for entry mode `10`; for this card the spec is not explicit (MasterCard Fleet is credit-regulated per §10.1.8; Element 12 (p.372) names Accel and STAR credential-on-file payments).

**36 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 205 — needs SME confirmation (tokenization)

**Scope:** **60 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**60 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 197 — Coverage gap (scenarios deferred)

**Scope:** **72 scenarios with no TCs** (no TD files exist)

**72 of 133 planned scenarios (54%) produced no test cases.**

Source: `accel_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (24), `SUPERMARKET-ATTENDED` (24), `UTILITIES-ATTENDED` (24).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 198 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `86`, `95`

**Appendix J entry modes `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*.

Entry modes seen in positives: `02`, `05`, `07`, `10`, `80`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 199 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 446 TCs** (rules only checked inside happy paths)

**None of the 433 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **433**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **433**; negative share 0.287.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR20 — Accel PINless POS Debit

**Source S.No range:** 207-222 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 218 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 219 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 220 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 221 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 215 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `accel_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 216 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 31 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 217 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR21 — Texaco Proprietary

**Source S.No range:** 223-231 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 228 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 229 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 230 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 226 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `texaco_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 227 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR22 — FleetCor Fleet

**Source S.No range:** 232-240 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 236 — waiting for client value (placeholder terminal)

**Scope:** **326 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**326 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 237 — waiting for client value (test-card data)

**Scope:** **2 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (2), *Card Discretionary Block Data* (2).

**Effect:** 2 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 238 — external specification (Petroleum spec)

**Scope:** **All 329 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 239 — needs SME confirmation (tokenization)

**Scope:** **53 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**53 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 234 — Coverage gap (scenarios deferred)

**Scope:** **30 scenarios with no TCs** (no TD files exist)

**30 of 67 planned scenarios (44%) produced no test cases.**

Source: `fleetcor_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (10), `SUPERMARKET-ATTENDED` (10), `UTILITIES-ATTENDED` (10).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 235 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 329 TCs** (rules only checked inside happy paths)

**None of the 422 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **422**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **422**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR23 — NetSpend Stored Value

**Source S.No range:** 241-254 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 251 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 252 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 253 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 249 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `netspend_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 250 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 451 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **451**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **451**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR24 — ESI Loyalty (Canada) Stored Value

**Source S.No range:** 255-268 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 265 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 266 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 267 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 263 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `esi_loyalty_canada_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 264 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 451 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **451**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **451**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR25 — Everywhere Gift Card Stored Value

**Source S.No range:** 269-282 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 279 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 280 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 281 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 277 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `everywhere_gift_card_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 278 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 451 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **451**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **451**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR26 — NYCE Debit

**Source S.No range:** 283-291 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 287 — waiting for client value (placeholder terminal)

**Scope:** **409 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**409 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 288 — waiting for client value (test-card data)

**Scope:** **411 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (664), *Card Discretionary Block Data* (409), *Encrypted PIN Block Data* (408).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 411 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 289 — needs SME / client (EMV AID pending)

**Scope:** **168 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for NYCE Debit.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **168 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for NYCE DEBIT pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 290 — needs SME confirmation (tokenization)

**Scope:** **61 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**61 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 284 — Coverage gap (scenarios deferred)

**Scope:** **72 scenarios with no TCs** (no TD files exist)

**72 of 132 planned scenarios (54%) produced no test cases.**

Source: `nyce_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (24), `SUPERMARKET-ATTENDED` (24), `UTILITIES-ATTENDED` (24).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 285 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `86`, `95`

**Appendix J entry modes `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*.

Entry modes seen in positives: `02`, `05`, `07`, `80`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 286 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 412 TCs** (rules only checked inside happy paths)

**None of the 402 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **402**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **402**; negative share 0.282.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR27 — NYCE PINless POS Debit

**Source S.No range:** 292-307 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 303 — waiting for client value (placeholder terminal)

**Scope:** **279 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**279 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 304 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 305 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 306 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 300 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `nyce_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 301 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 31 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 302 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 280 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.207.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR28 — Cardlock (BP PayPoint) Fleet

**Source S.No range:** 308-316 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 312 — waiting for client value (placeholder terminal)

**Scope:** **376 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**376 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 313 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (2).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 314 — external specification (Petroleum spec)

**Scope:** **All 378 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 315 — needs SME confirmation (tokenization)

**Scope:** **63 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**63 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 310 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 93 planned scenarios (48%) produced no test cases.**

Source: `cardlock_bp_paypoint_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 311 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 378 TCs** (rules only checked inside happy paths)

**None of the 417 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **417**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **417**; negative share 0.312.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR29 — Acormida (BP PayPoint) Fleet

**Source S.No range:** 317-325 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 321 — waiting for client value (placeholder terminal)

**Scope:** **376 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**376 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 322 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (2).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 323 — external specification (Petroleum spec)

**Scope:** **All 378 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 324 — needs SME confirmation (tokenization)

**Scope:** **63 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**63 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 319 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 93 planned scenarios (48%) produced no test cases.**

Source: `acormida_bp_paypoint_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 320 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 378 TCs** (rules only checked inside happy paths)

**None of the 417 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **417**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **417**; negative share 0.312.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR30 — Citi Proprietary

**Source S.No range:** 326-334 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 331 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 332 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 333 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 329 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `citi_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 330 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR31 — COMDATA Fleet Fleet

**Source S.No range:** 335-344 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 340 — waiting for client value (placeholder terminal)

**Scope:** **366 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**366 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 341 — waiting for client value (test-card data)

**Scope:** **1 TC**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (1), *Card Discretionary Block Data* (1).

**Effect:** 1 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 342 — external specification (Petroleum spec)

**Scope:** **All 368 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 343 — needs SME confirmation (tokenization)

**Scope:** **61 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**61 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 338 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 88 planned scenarios (51%) produced no test cases.**

Source: `comdata_fleet_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 339 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 368 TCs** (rules only checked inside happy paths)

**None of the 467 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **467**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **467**; negative share 0.315.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR32 — Sun Oil Proprietary

**Source S.No range:** 345-353 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 350 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 351 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 352 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 348 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `sun_oil_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 349 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR33 — First Data Loyalty solutions Loyalty

**Source S.No range:** 354-361 · **Open items:** 2 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 359 — waiting for client value (placeholder terminal)

**Scope:** **233 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**233 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 360 — waiting for client value (test-card data)

**Scope:** **233 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (368), *Card Discretionary Block Data* (232).

**Effect:** 233 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 357 — Coverage gap (scenarios deferred)

**Scope:** **36 scenarios with no TCs** (no TD files exist)

**36 of 71 planned scenarios (50%) produced no test cases.**

Source: `first_data_loyalty_solutions_loyalty\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (12), `SUPERMARKET-ATTENDED` (12), `UTILITIES-ATTENDED` (12).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 358 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 234 TCs** (rules only checked inside happy paths)

**None of the 363 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **363**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **363**; negative share 0.269.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR34 — ECA/TeleCheck Debit Proprietary

**Source S.No range:** 362-370 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 367 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 368 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 369 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 365 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `eca_telecheck_debit_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 366 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR35 — HSBC Direct Proprietary

**Source S.No range:** 371-379 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 376 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 377 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 378 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 374 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `hsbc_direct_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 375 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR36 — A Toda Hora Banco Popular Debit

**Source S.No range:** 380-386 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 383 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 384 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 385 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 381 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `a_toda_hora_banco_popular_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 382 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR37 — A Toda Hora Banco Popular PINless POS Debit

**Source S.No range:** 387-401 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 397 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 398 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 399 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 400 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 395 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `a_toda_hora_banco_popular_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 396 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR38 — A Toda Hora Banco Popular EBT

**Source S.No range:** 402-413 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 410 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 411 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 412 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 407 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `a_toda_hora_banco_popular_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 408 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 409 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR39 — Car Care Proprietary

**Source S.No range:** 414-422 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 419 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 420 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 421 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 417 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `car_care_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 418 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR40 — Maestro Direct Debit

**Source S.No range:** 423-431 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 427 — needs SME confirmation (recommended table)

**Scope:** **152 TCs**

**MasterCard/Maestro follow-ons mostly do not send the Transaction Link Identifier (Table 072).**

**Appendix I Table 072** (p.627-628): *"Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the value and send in request for subsequent transactions."*

152 TCs have follow-on legs without Table 072 (and 60 TCs with TOR legs without it); 4 follow-on legs do send it. The spec says *should*, so it is not a hard rule.

**Action:** SME to confirm whether Table 072 is expected on every MasterCard/Maestro follow-on; if yes, send it as a runtime-linked value.

##### [ ] S.No 428 — waiting for client value (placeholder terminal)

**Scope:** **421 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**421 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 429 — waiting for client value (test-card data)

**Scope:** **423 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (680), *Card Discretionary Block Data* (421), *Encrypted PIN Block Data* (420).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 423 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 430 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 424 — Coverage gap (scenarios deferred)

**Scope:** **72 scenarios with no TCs** (no TD files exist)

**72 of 132 planned scenarios (54%) produced no test cases.**

Source: `maestro_direct_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (24), `SUPERMARKET-ATTENDED` (24), `UTILITIES-ATTENDED` (24).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 425 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `86`, `95`

**Appendix J entry modes `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*.

Entry modes seen in positives: `02`, `05`, `07`, `80`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 426 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 424 TCs** (rules only checked inside happy paths)

**None of the 404 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **404**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **404**; negative share 0.274.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR41 — Maestro Direct PINless POS Debit

**Source S.No range:** 432-447 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 443 — waiting for client value (placeholder terminal)

**Scope:** **287 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**287 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 444 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 445 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 446 — needs SME confirmation (tokenization)

**Scope:** **32 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**32 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 440 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `maestro_direct_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 441 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 32 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 442 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 288 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.201.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR42 — Bank of America PayPoint Debit

**Source S.No range:** 448-454 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 451 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 452 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 453 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 449 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `bank_of_america_paypoint_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 450 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR43 — Bank of America PayPoint PINless POS Debit

**Source S.No range:** 455-469 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 465 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 466 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 467 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 468 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 463 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `bank_of_america_paypoint_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 464 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR44 — Wells Fargo PayPoint Debit

**Source S.No range:** 470-476 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 473 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 474 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 475 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 471 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `wells_fargo_paypoint_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 472 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR45 — Wells Fargo PayPoint PINless POS Debit

**Source S.No range:** 477-491 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 487 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 488 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 489 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 490 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 485 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `wells_fargo_paypoint_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 486 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR46 — Bank of America Direct Debit

**Source S.No range:** 492-498 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 495 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 496 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 497 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 493 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `bank_of_america_direct_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 494 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR47 — Bank of America Direct PINless POS Debit

**Source S.No range:** 499-513 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 509 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 510 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 511 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 512 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 507 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `bank_of_america_direct_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 508 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR48 — ConnectPay Debit

**Source S.No range:** 514-520 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 517 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 518 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 519 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 515 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `connectpay_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 516 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR49 — ConnectPay PINless POS Debit

**Source S.No range:** 521-535 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 531 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 532 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 533 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 534 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 529 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `connectpay_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 530 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR50 — Wells Fargo Direct Debit

**Source S.No range:** 536-542 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 539 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 540 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 541 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 537 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `wells_fargo_direct_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 538 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR51 — Wells Fargo Direct PINless POS Debit

**Source S.No range:** 543-557 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 553 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 554 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 555 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 556 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 551 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `wells_fargo_direct_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 552 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR52 — PayPoint Stored Value

**Source S.No range:** 558-571 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 568 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 569 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 570 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 566 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `paypoint_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 567 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 451 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **451**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **451**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR53 — PayPoint Check

**Source S.No range:** 572-583 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 580 — waiting for client value (placeholder terminal)

**Scope:** **176 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**176 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `QU36070249001`, `PW50070866001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 581 — waiting for client value (test-card data)

**Scope:** **176 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (176), *Card Discretionary Block Data* (171).

**Effect:** 176 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 582 — needs SME confirmation (tokenization)

**Scope:** **18 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**18 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 578 — Coverage gap (scenarios deferred)

**Scope:** **21 scenarios with no TCs** (no TD files exist)

**21 of 50 planned scenarios (42%) produced no test cases.**

Source: `paypoint_check\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (7), `SUPERMARKET-ATTENDED` (7), `UTILITIES-ATTENDED` (7).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 579 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 177 TCs** (rules only checked inside happy paths)

**None of the 351 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **351**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **351**; negative share 0.073.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR54 — Interlink Debit

**Source S.No range:** 584-591 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 588 — waiting for client value (placeholder terminal)

**Scope:** **410 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**410 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 589 — waiting for client value (test-card data)

**Scope:** **412 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (665), *Card Discretionary Block Data* (410), *Encrypted PIN Block Data* (409).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 412 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 590 — needs SME confirmation (tokenization)

**Scope:** **61 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**61 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 585 — Coverage gap (scenarios deferred)

**Scope:** **72 scenarios with no TCs** (no TD files exist)

**72 of 132 planned scenarios (54%) produced no test cases.**

Source: `interlink_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (24), `SUPERMARKET-ATTENDED` (24), `UTILITIES-ATTENDED` (24).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 586 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `86`, `95`

**Appendix J entry modes `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*.

Entry modes seen in positives: `02`, `05`, `07`, `80`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 587 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 413 TCs** (rules only checked inside happy paths)

**None of the 409 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **409**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **409**; negative share 0.283.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR55 — Interlink PINless POS Debit

**Source S.No range:** 592-607 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 603 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 604 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 605 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 606 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 600 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `interlink_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 601 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 31 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 602 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR56 — HRS Stored Value

**Source S.No range:** 608-621 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 618 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 619 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 620 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 616 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `hrs_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 617 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 451 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **451**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **451**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR57 — Walmart MDEX EBT

**Source S.No range:** 622-634 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 630 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 631 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 632 — needs SME confirmation (program of authorizer)

**Scope:** **365 TCs**

**Walmart MDEX is a WIC authorizer, but the BR tests it as food-stamp EBT.**

**Appendix C** (p.512) lists *"50 Walmart MDEX WIC"* (authorizer type **WIC**); §10.5.5.4 (p.120) names only Nevada, Kentucky and ACS WIC as eWIC authorizers. The BR sends Card Type `073` food-stamp transactions (purchases, returns, balance inquiries).

**Action:** SME to confirm whether Walmart MDEX is processed as eWIC (§10.5.5 prompt codes `…086`, no returns) or as food-stamp EBT.

##### [ ] S.No 633 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 627 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `walmart_mdex_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 628 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 629 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR58 — Bank of America/Deluxe EBT

**Source S.No range:** 635-646 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 643 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 644 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 645 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 640 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `bank_of_america_deluxe_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 641 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 642 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR59 — Transactive EBT (Texas) EBT

**Source S.No range:** 647-658 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 655 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 656 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 657 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 652 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `transactive_ebt_texas_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 653 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 654 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR60 — The Home Depot Gift Card Stored Value

**Source S.No range:** 659-672 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 669 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 670 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 671 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 667 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `the_home_depot_gift_card_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 668 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 451 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **451**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **451**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR61 — First Data Standard Gift Card Stored Value

**Source S.No range:** 673-686 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 683 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 684 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 685 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 681 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `first_data_standard_gift_card_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 682 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 452 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **452**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **452**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR62 — HSBC PayPoint Proprietary

**Source S.No range:** 687-695 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 692 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 693 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 694 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 690 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `hsbc_paypoint_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 691 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR63 — WEX ISO Fleet

**Source S.No range:** 696-705 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 701 — waiting for client value (placeholder terminal)

**Scope:** **377 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**377 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 702 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (2).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 703 — external specification (Petroleum spec)

**Scope:** **All 379 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 704 — needs SME confirmation (tokenization)

**Scope:** **63 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**63 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 699 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 93 planned scenarios (48%) produced no test cases.**

Source: `wex_iso_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 700 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 379 TCs** (rules only checked inside happy paths)

**None of the 417 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **417**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **417**; negative share 0.314.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR64 — Shazam Debit

**Source S.No range:** 706-714 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 710 — waiting for client value (placeholder terminal)

**Scope:** **409 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**409 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 711 — waiting for client value (test-card data)

**Scope:** **411 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (664), *Card Discretionary Block Data* (409), *Encrypted PIN Block Data* (408).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 411 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 712 — needs SME / client (EMV AID pending)

**Scope:** **168 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for Shazam Debit.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **168 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for SHAZAM DEBIT pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 713 — needs SME confirmation (tokenization)

**Scope:** **61 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**61 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 707 — Coverage gap (scenarios deferred)

**Scope:** **72 scenarios with no TCs** (no TD files exist)

**72 of 132 planned scenarios (54%) produced no test cases.**

Source: `shazam_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (24), `SUPERMARKET-ATTENDED` (24), `UTILITIES-ATTENDED` (24).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 708 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `86`, `95`

**Appendix J entry modes `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*.

Entry modes seen in positives: `02`, `05`, `07`, `80`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 709 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 412 TCs** (rules only checked inside happy paths)

**None of the 401 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **401**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **401**; negative share 0.282.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR65 — Shazam PINless POS Debit

**Source S.No range:** 715-730 · **Open items:** 4 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 726 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 727 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 728 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 729 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 723 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `shazam_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 724 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 31 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 725 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR66 — Deluxe EBT

**Source S.No range:** 731-742 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 739 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 740 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 741 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 736 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `deluxe_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 737 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 738 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR67 — Transactive EBT (Illinois) EBT

**Source S.No range:** 743-754 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 751 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 752 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 753 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 748 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `transactive_ebt_illinois_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 749 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 750 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR68 — A Toda Hora Global Debit

**Source S.No range:** 755-761 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 758 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 759 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 760 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 756 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `a_toda_hora_global_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 757 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR69 — A Toda Hora Global PINless POS Debit

**Source S.No range:** 762-776 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 772 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 773 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 774 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 775 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 770 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `a_toda_hora_global_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 771 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR70 — A Toda Hora Global EBT

**Source S.No range:** 777-788 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 785 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 786 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 787 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 782 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `a_toda_hora_global_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 783 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 784 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR71 — Northeast Coalition of States EBT

**Source S.No range:** 789-800 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 797 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 798 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 799 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 794 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `northeast_coalition_of_states_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 795 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 796 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR72 — Western States EBT Association EBT

**Source S.No range:** 801-812 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 809 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 810 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 811 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 806 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `western_states_ebt_association_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 807 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 808 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR73 — Southern Alliance of States EBT

**Source S.No range:** 813-824 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 821 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 822 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 823 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 818 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `southern_alliance_of_states_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 819 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 820 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR74 — Lockheed Martin INS EBT

**Source S.No range:** 825-836 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 833 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 834 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 835 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 830 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `lockheed_martin_ins_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 831 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 832 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR75 — Credit Union 24-FID Debit

**Source S.No range:** 837-843 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 840 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 841 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 842 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 838 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `credit_union_24_fid_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 839 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR76 — Credit Union 24-FID PINless POS Debit

**Source S.No range:** 844-858 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 854 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 855 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 856 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 857 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 852 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `credit_union_24_fid_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 853 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR77 — Stored Value Systems Stored Value

**Source S.No range:** 859-872 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 869 — waiting for client value (placeholder terminal)

**Scope:** **539 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**539 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 870 — waiting for client value (test-card data)

**Scope:** **540 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (817), *Card Discretionary Block Data* (538).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 540 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 871 — needs SME confirmation (tokenization)

**Scope:** **65 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**65 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 867 — Coverage gap (scenarios deferred)

**Scope:** **159 scenarios with no TCs** (no TD files exist)

**159 of 263 planned scenarios (60%) produced no test cases.**

Source: `stored_value_systems_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (53), `SUPERMARKET-ATTENDED` (53), `UTILITIES-ATTENDED` (53).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 868 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 542 TCs** (rules only checked inside happy paths)

**None of the 451 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **451**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **451**; negative share 0.232.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR78 — Wright Express Fleet

**Source S.No range:** 873-885 · **Open items:** 5 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 880 — waiting for client value (placeholder terminal)

**Scope:** **523 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**523 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 881 — waiting for client value (test-card data)

**Scope:** **2 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (2), *Card Discretionary Block Data* (2).

**Effect:** 2 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 882 — needs SME / client (EMV AID pending)

**Scope:** **161 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for Wright Express Fleet.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **161 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for WRIGHT_EXPRESS FLEET pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 883 — external specification (Petroleum spec)

**Scope:** **All 525 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 884 — needs SME confirmation (tokenization)

**Scope:** **60 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**60 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 877 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 129 planned scenarios (48%) produced no test cases.**

Source: `wright_express_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 878 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 59 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 879 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 525 TCs** (rules only checked inside happy paths)

**None of the 636 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **636**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **636**; negative share 0.305.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR79 — Gascard Fleet

**Source S.No range:** 886-895 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 891 — waiting for client value (placeholder terminal)

**Scope:** **376 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**376 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 892 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (2).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 893 — external specification (Petroleum spec)

**Scope:** **All 378 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 894 — needs SME confirmation (tokenization)

**Scope:** **63 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**63 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 889 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 93 planned scenarios (48%) produced no test cases.**

Source: `gascard_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 890 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 378 TCs** (rules only checked inside happy paths)

**None of the 417 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **417**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **417**; negative share 0.312.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR80 — Nevada EBT

**Source S.No range:** 896-908 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 905 — waiting for client value (placeholder terminal)

**Scope:** **371 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**371 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 906 — waiting for client value (test-card data)

**Scope:** **371 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (544), *Card Discretionary Block Data* (368), *Encrypted PIN Block Data* (367).

**Effect:** 371 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 907 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 903 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 122 planned scenarios (51%) produced no test cases.**

Source: `nevada_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 904 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 372 TCs** (rules only checked inside happy paths)

**None of the 447 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **447**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **447**; negative share 0.228.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR81 — Kentucky EBT

**Source S.No range:** 909-921 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 918 — waiting for client value (placeholder terminal)

**Scope:** **371 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**371 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 919 — waiting for client value (test-card data)

**Scope:** **371 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (544), *Card Discretionary Block Data* (368), *Encrypted PIN Block Data* (367).

**Effect:** 371 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 920 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 916 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 122 planned scenarios (51%) produced no test cases.**

Source: `kentucky_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 917 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 372 TCs** (rules only checked inside happy paths)

**None of the 447 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **447**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **447**; negative share 0.228.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR82 — Sinclair Proprietary

**Source S.No range:** 922-930 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 927 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 928 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 929 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 925 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `sinclair_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 926 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR83 — ACS Direct EBT

**Source S.No range:** 931-942 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 939 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 940 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 941 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 936 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `acs_direct_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 937 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 938 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR84 — BUYCheck Check

**Source S.No range:** 943-954 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 951 — waiting for client value (placeholder terminal)

**Scope:** **176 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**176 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `QU36070249001`, `PW50070866001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 952 — waiting for client value (test-card data)

**Scope:** **176 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (176), *Card Discretionary Block Data* (171).

**Effect:** 176 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 953 — needs SME confirmation (tokenization)

**Scope:** **18 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**18 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 949 — Coverage gap (scenarios deferred)

**Scope:** **21 scenarios with no TCs** (no TD files exist)

**21 of 50 planned scenarios (42%) produced no test cases.**

Source: `buycheck_check\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (7), `SUPERMARKET-ATTENDED` (7), `UTILITIES-ATTENDED` (7).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 950 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 177 TCs** (rules only checked inside happy paths)

**None of the 351 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **351**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **351**; negative share 0.073.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR85 — WEX OTR Fleet Fleet

**Source S.No range:** 955-964 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 960 — waiting for client value (placeholder terminal)

**Scope:** **347 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**347 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 961 — waiting for client value (test-card data)

**Scope:** **3 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (3), *Card Discretionary Block Data* (2).

**Effect:** 3 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 962 — external specification (Petroleum spec)

**Scope:** **All 349 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 963 — needs SME confirmation (tokenization)

**Scope:** **58 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**58 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 958 — Coverage gap (scenarios deferred)

**Scope:** **45 scenarios with no TCs** (no TD files exist)

**45 of 93 planned scenarios (48%) produced no test cases.**

Source: `wex_otr_fleet_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (15), `SUPERMARKET-ATTENDED` (15), `UTILITIES-ATTENDED` (15).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 959 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 349 TCs** (rules only checked inside happy paths)

**None of the 434 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **434**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **434**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR86 — EDS EBT

**Source S.No range:** 965-976 · **Open items:** 3 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 973 — waiting for client value (placeholder terminal)

**Scope:** **363 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**363 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 974 — waiting for client value (test-card data)

**Scope:** **364 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (548), *Card Discretionary Block Data* (362), *Encrypted PIN Block Data* (362).

**Effect:** 364 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 975 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 970 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 115 planned scenarios (54%) produced no test cases.**

Source: `eds_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 971 — Coverage gap (supported transaction never tested)

**Scope:** **No TC exists**

**Spec-supported transactions of this card program have no positive test.**

**EBT Cash Benefit (Card Type `074`) is never tested**: §10.5.1.5 (p.112) *"EBT processing supports the following tender types: • Food stamps • Cash benefits"*; §10.5.3 (p.114) lists Cash Benefit Purchase, Cash Benefit Reversal (Void), Cash Benefit Purchase with Cash Back and Cash Benefit Balance Inquiry. Every TC uses `073` (food stamps); `coverage_report.json` itself lists `074` as *missing*.

**Fix:** add happy-path TCs for these transactions (or record an SME exclusion).

##### [ ] S.No 972 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 365 TCs** (rules only checked inside happy paths)

**None of the 439 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **439**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **439**; negative share 0.247.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR87 — ACS WIC EBT

**Source S.No range:** 977-989 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 986 — waiting for client value (placeholder terminal)

**Scope:** **371 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**371 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 987 — waiting for client value (test-card data)

**Scope:** **371 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (544), *Card Discretionary Block Data* (368), *Encrypted PIN Block Data* (367).

**Effect:** 371 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 988 — needs SME confirmation (tokenization)

**Scope:** **41 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**41 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 984 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 122 planned scenarios (51%) produced no test cases.**

Source: `acs_wic_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 985 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 372 TCs** (rules only checked inside happy paths)

**None of the 447 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **447**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **447**; negative share 0.228.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR88 — STAR Signature Debit Signature Debit

**Source S.No range:** 990-1001 · **Open items:** 6 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 995 — waiting for client value (placeholder terminal)

**Scope:** **446 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**446 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 996 — waiting for client value (test-card data)

**Scope:** **242 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (519).

**Effect:** 242 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 997 — needs SME / client (EMV AID pending)

**Scope:** **128 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for STAR Signature Debit Signature Debit.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **128 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for STAR_SIGNATURE_DEBIT SIGNATURE_DEBIT pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 998 — needs SME confirmation (spec conflict)

**Scope:** **80 TCs**

**Follow-on expiry format after a keyed / chip-fallback-to-manual / COF original is a spec conflict - and this BR keeps MMYY.**

**Element 12** (p.372): *"For a card whose number has been manually entered, the expiration date is in MMYY format"*; **Appendix J footnote 1** (p.638): follow-ons keep the original PAN entry mode. **§10.1.8.2** (p.94-95, credit) / **§10.2.5.2** (p.105, debit): follow-ons carry *"the 4 digit Expiration Date (Storage format – YYMM)"*. The spec does not say which wins for a keyed original; the TCs themselves raise *"SME_QUESTION: card data form of a follow-on of a keyed original"*.

Follow-ons that flip MMYY→YYMM: **0 TCs**; follow-ons that keep MMYY: **80 TCs**.

**Action:** SME/BUYPASS to decide; then make every BR consistent.

##### [ ] S.No 999 — needs SME confirmation (COF applicability)

**Scope:** **45 TCs**

**POS Entry Mode 10 (Credential on File) used for Signature_Debit / Star_Signature_Debit.**

Appendix J footnote 2 names only Visa, MasterCard, Discover and Amex credit for entry mode `10`; for this card the spec is not explicit (MasterCard Fleet is credit-regulated per §10.1.8; Element 12 (p.372) names Accel and STAR credential-on-file payments).

**45 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 1000 — needs SME confirmation (tokenization)

**Scope:** **52 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**52 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 992 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 93 planned scenarios (45%) produced no test cases.**

Source: `star_signature_debit_signature_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 993 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 53 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 994 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 447 TCs** (rules only checked inside happy paths)

**None of the 364 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **364**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **364**; negative share 0.3.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR89 — Comdata Corporation Proprietary

**Source S.No range:** 1002-1010 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1007 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1008 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1009 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1005 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `comdata_corporation_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1006 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR90 — Optis (Omaha) Cycle Debit

**Source S.No range:** 1011-1017 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1014 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1015 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1016 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1012 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `optis_omaha_cycle_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1013 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR91 — Optis (Omaha) Cycle PINless POS Debit

**Source S.No range:** 1018-1032 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1028 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1029 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1030 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 1031 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1026 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `optis_omaha_cycle_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1027 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR92 — LML Check Service Check

**Source S.No range:** 1033-1044 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1041 — waiting for client value (placeholder terminal)

**Scope:** **176 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**176 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `QU36070249001`, `PW50070866001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1042 — waiting for client value (test-card data)

**Scope:** **176 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (176), *Card Discretionary Block Data* (171).

**Effect:** 176 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1043 — needs SME confirmation (tokenization)

**Scope:** **18 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**18 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1039 — Coverage gap (scenarios deferred)

**Scope:** **21 scenarios with no TCs** (no TD files exist)

**21 of 50 planned scenarios (42%) produced no test cases.**

Source: `lml_check_service_check\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (7), `SUPERMARKET-ATTENDED` (7), `UTILITIES-ATTENDED` (7).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1040 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 177 TCs** (rules only checked inside happy paths)

**None of the 351 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **351**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **351**; negative share 0.073.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR93 — Alliance Data Systems Proprietary

**Source S.No range:** 1045-1053 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1050 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1051 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1052 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1048 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `alliance_data_systems_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1049 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR94 — Voyager Fleet

**Source S.No range:** 1054-1066 · **Open items:** 5 · **Coverage gaps:** 3

#### Open items for SME / BA validation

##### [ ] S.No 1061 — waiting for client value (placeholder terminal)

**Scope:** **470 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**470 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1062 — waiting for client value (test-card data)

**Scope:** **2 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (2), *Card Discretionary Block Data* (2).

**Effect:** 2 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1063 — needs SME / client (EMV AID pending)

**Scope:** **159 TCs**

**EMV chip data uses the MasterCard AID as a stand-in for Voyager Fleet.**

**Element 190** (p.478): *"All data elements must contain the exact values that were present on the card to terminal interface"* and the AID (9F06) or DF Name (84) must be included. **159 TCs** carry AID `A0000000041010` (the AID of this run's MasterCard credit tests); the TCs note *"EMV AID for VOYAGER FLEET pending SME (SME-EMV-01)"*.

**Action:** SME/client to supply the AID of the test card for this network (and the chip data generated with it).

##### [ ] S.No 1064 — external specification (Petroleum spec)

**Scope:** **All 472 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 1065 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1058 — Coverage gap (scenarios deferred)

**Scope:** **63 scenarios with no TCs** (no TD files exist)

**63 of 129 planned scenarios (48%) produced no test cases.**

Source: `voyager_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (21), `SUPERMARKET-ATTENDED` (21), `UTILITIES-ATTENDED` (21).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1059 — Coverage gap (spec entry modes never tested)

**Scope:** **Entry modes never tested:** `80`, `86`, `95`

**Appendix J entry modes `80`, `86`, `95` are never used by a positive TC of this EMV-capable card.**

**Appendix J** (p.638): `80` = *chip card – unaltered track data read (used for contact EMV fall back to swiped)*, `86` = *dual interface contactless chip to contact chip*, `95` = *ICC read – CVV data unreliable*. **§10.14.4 EMV Fallback** (p.162): when the device is EMV enabled, the card is chip and the card is swiped - *"Always send the Fallback Entry Mode of '80' or spec equivalent"*. The BR's 53 "Chip Fallback" TCs use `79` (fallback to **manual**), not the swiped fallback `80`.

Entry modes seen in positives: `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`.

**Fix:** add at least one positive per missing mode (fallback swipe `80x` with full Track 2 and a chip service code `2xx`; `86x`, `95x` as EMV requests with Segment 130), or record an SME exclusion.

##### [ ] S.No 1060 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 472 TCs** (rules only checked inside happy paths)

**None of the 807 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **807**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **807**; negative share 0.288.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR95 — Unocal Corporation Proprietary

**Source S.No range:** 1067-1075 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1072 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1073 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1074 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1070 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `unocal_corporation_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1071 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR96 — Fleet One Fleet

**Source S.No range:** 1076-1085 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1081 — waiting for client value (placeholder terminal)

**Scope:** **326 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**326 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1082 — waiting for client value (test-card data)

**Scope:** **2 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (2), *Card Discretionary Block Data* (2).

**Effect:** 2 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1083 — external specification (Petroleum spec)

**Scope:** **All 329 TCs** (fleet content)

**Fleet-specific processing rules are outside ATL105.**

**§10.6 Fleet Card Processing Requirements** (p.123): *"Please refer to the most recent version of the following documents for fleet card processing requirements: • BUYPASS® Platform Petroleum Industry Processing Specifications"*. This validation used ATL105 only, so fleet prompts (Segment 101 content), product restrictions and authorizer-specific rules were not judged.

**Action:** validate the fleet prompts/products of this BR against the Petroleum Industry Processing Specifications.

##### [ ] S.No 1084 — needs SME confirmation (tokenization)

**Scope:** **53 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**53 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1079 — Coverage gap (scenarios deferred)

**Scope:** **30 scenarios with no TCs** (no TD files exist)

**30 of 67 planned scenarios (44%) produced no test cases.**

Source: `fleet_one_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (10), `SUPERMARKET-ATTENDED` (10), `UTILITIES-ATTENDED` (10).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1080 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 329 TCs** (rules only checked inside happy paths)

**None of the 435 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **435**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **435**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR97 — Jeanie Direct Debit

**Source S.No range:** 1086-1092 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1089 — waiting for client value (placeholder terminal)

**Scope:** **252 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**252 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1090 — waiting for client value (test-card data)

**Scope:** **253 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (421), *Card Discretionary Block Data* (252), *Encrypted PIN Block Data* (251).

**Effect:** 253 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1091 — needs SME confirmation (tokenization)

**Scope:** **62 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**62 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1087 — Coverage gap (scenarios deferred)

**Scope:** **48 scenarios with no TCs** (no TD files exist)

**48 of 88 planned scenarios (54%) produced no test cases.**

Source: `jeanie_direct_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (16), `SUPERMARKET-ATTENDED` (16), `UTILITIES-ATTENDED` (16).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1088 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 253 TCs** (rules only checked inside happy paths)

**None of the 189 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **189**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **189**; negative share 0.292.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR98 — Jeanie Direct PINless POS Debit

**Source S.No range:** 1093-1107 · **Open items:** 4 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1103 — waiting for client value (placeholder terminal)

**Scope:** **278 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**278 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `KC47645707001`, `JX41894821002`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1104 — waiting for client value (test-card data)

**Scope:** **85 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (173).

**Effect:** 85 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1105 — needs SME confirmation (PINless card type / label)

**Scope:** **16 TCs**

**Totals Card Label 'CC' does not match the card family of the totalled transaction (Element 13 gives DB).**

PINless TCs total under `CC` (credit). If PINless is a debit card (Element 13 `DB`) the label is wrong; ATL105 does not state the PINless Card Type (`020` + Table 021, or `011`/`012`).

**16 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 1106 — needs SME confirmation (tokenization)

**Scope:** **31 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**31 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1101 — Coverage gap (scenarios deferred)

**Scope:** **42 scenarios with no TCs** (no TD files exist)

**42 of 86 planned scenarios (48%) produced no test cases.**

Source: `jeanie_direct_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `MAIL_ORDER-ATTENDED` (14), `SUPERMARKET-ATTENDED` (14), `UTILITIES-ATTENDED` (14).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1102 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 279 TCs** (rules only checked inside happy paths)

**None of the 367 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **367**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **367**; negative share 0.208.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BR99 — Optum Proprietary

**Source S.No range:** 1108-1116 · **Open items:** 3 · **Coverage gaps:** 2

#### Open items for SME / BA validation

##### [ ] S.No 1113 — waiting for client value (placeholder terminal)

**Scope:** **372 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**372 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`, `JX41894821002`, `KC47645707001`, `QU36070249001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1114 — waiting for client value (test-card data)

**Scope:** **373 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (613), *Card Discretionary Block Data* (370).

**Effect:** 373 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1115 — needs SME confirmation (tokenization)

**Scope:** **54 TCs**

**Contactless Mobile (entry mode `82`) TCs wait on an SME decision about tokenization.**

The TCs say *"segment 123 PENDING_SME - SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized'"*. **§11.1.1** (p.168): Segment 123 *"is required on all initial and recurring transactions involving tokenized data"*; **Appendix J** `82` = *contactless mobile commerce device*.

**54 TCs** depend on the answer (Segment 123 needed or not).

**Action:** SME decision on SME-SEG-123.

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1111 — Coverage gap (scenarios deferred)

**Scope:** **40 scenarios with no TCs** (no TD files exist)

**40 of 98 planned scenarios (40%) produced no test cases.**

Source: `optum_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`.
Deferred contexts: `SUPERMARKET-ATTENDED` (20), `UTILITIES-ATTENDED` (20).
Reason recorded: *deferred_pending_sme: context &lt;X&gt; waits for an SME decision (scenario listed, test cases deferred)*.

Ch. 4 *Supported Industries* (p.50) lists General Retail, Hospitality, Supermarket, Mail Order, Utilities and Petroleum; whole merchant types stay untested until the SME decides.

**Fix:** get the SME decision on the deferred contexts and regenerate.

##### [ ] S.No 1112 — Coverage gap (no dedicated test per spec rule)

**Scope:** **All 373 TCs** (rules only checked inside happy paths)

**None of the 179 request rules extracted for this BR has its own dedicated test case.**

`coverage_report.json` → `rules`: `linked_request_rules` = **179**, `tested_by_own_test_case` = **0**, `referenced_on_happy_paths` = **179**; negative share 0.279.

A rule "referenced on a happy path" only shows a correct value is accepted; it never shows a wrong value is rejected.

**Fix:** treat rule coverage as indirect; add one-rule negatives for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry).

### BRDE — Data Element Validation (shared part)

**Source S.No range:** 1117-1132 · **Open items:** 4 · **Coverage gaps:** 1

#### Open items for SME / BA validation

##### [ ] S.No 1128 — waiting for client value (placeholder terminal)

**Scope:** **860 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**860 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1129 — waiting for client value (test-card data)

**Scope:** **201 TCs**

**Card values are provisional stand-ins awaiting the client's test cards.**

The delivery contract requires a provisional value of the element's own layout for each awaited value. Awaited fields in this BR: *Account Number* (199), *Card Discretionary Block Data* (182), *Encrypted PIN Block Data* (2), *Loyalty Account Number* (1).

**1 TCs** send an Encrypted PIN Block stand-in that is not hexadecimal; **Element 33** (p.382): *"PIN block composition is validated by hardware PIN encryption devices. If composition is invalid … the transaction is declined."*

**Effect:** 201 TCs cannot run until real card data (PAN/track/PIN block with KSN) is supplied.

**Action:** client supplies the test-card profiles; the generator substitutes them.

##### [ ] S.No 1130 — spec conflict (segment maximum)

**Scope:** **169 TCs**

**Segment 111 length 026 in an ECA/TeleCheck request.**

§11.3.1 (p.177) gives Segment 111 in an ECA/TeleCheck request a maximum length of **20**, but Tables 005 and 031 - both *"must be populated for all transactions"* (Appendix I p.555/569) - already need 26.

**169 TCs** affected.

**Action:** SME/BUYPASS decision; the generator then applies it consistently.

##### [ ] S.No 1131 — needs SME / spec (layout in separate TransArmor document)

**Scope:** **45 TCs**

**TransArmor Key / Key ID Load requests cannot be fully validated against ATL105.**

**§11.7.5 TransArmor Key and Key ID Load** (p.199) and **§12.15 TransArmor Load Data Segment** (p.253): *"For detailed information on TransArmor, refer the BUYPASS®_Platform_ATL105_Specification_Updates_for_TransArmor_Processing document, available on the Direct Platform Specifications Portal."* The Segment 116 layout (field order, lengths, Field Separators, Key ID) is only in that document.

Checked from ATL105 alone: the Terminal Identifier must start with `++` (Element 102, p.417) - the positive request uses `++41894821001`. Not checked: Segment Length `059`, the 8-character Hardware Version (Element 43 is 4 or 8, p.386) and Key ID.

**Action:** provide the TransArmor specification (or SME review) for these 45 TCs (2 positive, 8 boundary, 35 negative).

#### Coverage gaps for BA / SME decision

##### [ ] S.No 1127 — Coverage gap (no element checks planned)

**Scope:** **11 scenarios + 5 check classes with no TCs**

**11 of the 45 data-element scenarios have no check at all, and 5 check classes are not generated.**

`coverage_report.json` → `coverage_gaps`:
• *scenario_without_test_cases*, reason *"no check planned"*: Segments **101** Fleet, **103** EBT Data, **104** Purchase Card Data, **108** Loyalty Card Data, **114** SKU Data, **123** NFC Payment Tokenization Data, **135** Moneris Data (Request), **145** Enhanced Fleet Request, **151** InComm Market Basket Data, **153** Network Token Data Request, **156** EV Charging Data - none of their elements gets a length / character-type / valid-value check in this part.
• *check_class_not_generated*: Field Separator faults (*"Field Separators are a wire-encoding concern; the QE-shaped test data has none to remove o…"*); Appendix I sub-table ID / sub-table length faults (*"sub-table id / sub-table length faults inside a table's data (207 Appendix I tables) need …"*); EMV tag-level (TLV) faults inside EMV Chip Data (*"tag-level TLV faults inside EMV Chip Data need a TLV mutation; the EMV Chip Data Length re…"*); Chapter 11 conditional (`C`) fields (*"Chapter 11 'C' fields whose condition is prose, not machine-readable: SME list"*); an invalid code in one position of a composite field (Prompt Code 1 / 2-4, Table 005 1-2 / 3) (*"an invalid code in one position of a composite field (Prompt Code 1 / 2-4, Table 005 1-2 /…"*).

Not counted: `TS-ATL105-DATA-ELEMENT-SEG-COMMUNICATIONS-TEST-REQUEST` (the Communications Test Request has no segments; its own scenario is tested by TC-010520). Segment 143 Tax by Product Data is left out by the run with the spec's own reason (*"should only be included if instructed by your account manager"*, p.168) - accepted, not a gap.

**Fix:** plan element checks for these segments and the missing check classes, or record why they are out of scope.

### BROP — Terminal & Host Operations (shared part)

**Source S.No range:** 1133-1140 · **Open items:** 3 · **Coverage gaps:** 0

#### Open items for SME / BA validation

##### [ ] S.No 1137 — waiting for client value (placeholder terminal)

**Scope:** **42 TCs**

**The Terminal Identifier is a generated placeholder, not a BUYPASS-registered terminal.**

**Element 102** (p.417): *"Required for all transactions and messages. The Terminal Identifier must be assigned by and set up at BUYPASS."*

**42 TCs** list it in `awaiting_inputs` (*"… is a same-layout generated value"*); values used: `JX41894821001`.

**Effect:** no TC can run until the client's BUYPASS terminal IDs are supplied.

**Action:** client supplies the registered Terminal IDs per test merchant; the generator substitutes them.

##### [ ] S.No 1138 — needs SME / spec (layout in separate TransArmor document)

**Scope:** **2 TCs**

**TransArmor Key / Key ID Load requests cannot be fully validated against ATL105.**

**§11.7.5 TransArmor Key and Key ID Load** (p.199) and **§12.15 TransArmor Load Data Segment** (p.253): *"For detailed information on TransArmor, refer the BUYPASS®_Platform_ATL105_Specification_Updates_for_TransArmor_Processing document, available on the Direct Platform Specifications Portal."* The Segment 116 layout (field order, lengths, Field Separators, Key ID) is only in that document.

Checked from ATL105 alone: the Terminal Identifier must start with `++` (Element 102, p.417) - the positive request uses `++41894821001`. Not checked: Segment Length `059`, the 8-character Hardware Version (Element 43 is 4 or 8, p.386) and Key ID.

**Action:** provide the TransArmor specification (or SME review) for these 2 TCs (1 positive, 1 negative).

##### [ ] S.No 1139 — needs device / SME execution (no request by design)

**Scope:** **156 TCs** (no test-data file by design)

**156 of 199 TCs are device-behaviour checks with no request message.**

The delivery contract says device/terminal duties are certified here (*"device-only / not composed - no request by design"*). They carry `procedure` / `device_checkpoints` steps instead of test data, so they need a device or simulator, not the host harness.

**Action:** plan device-side execution (or SME sign-off) for these TCs; they cannot be run with the BUYPASS request files.

#### Coverage gaps for BA / SME decision

No item of this type is listed for this BR in the source report.
