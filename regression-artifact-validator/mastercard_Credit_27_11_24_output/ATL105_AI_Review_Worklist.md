# ATL105 AI review worklist - mastercard_Credit_27_11_24

Written 2026-11-27T17:07:33+05:30 by `knowledge_base/atl105_kb.py validate-run`. Work through parts A, B, C and E as step 4 of `knowledge_base/prompts/ATL105_VALIDATION_PROMPT.md` and respect part D. Record each result with `add-finding` against the run key of the part named in the row (it refuses rule ids and quotes that are not in the compendium), then run `finalize` once with the main run run key - it finalizes every part of the run set.

| Part | Short name | Run key |
|---|---|---|
| main run | main | `mastercard_Credit_27_11_24:main:20261127-170637-783596` |
| data element validation part | DE | `mastercard_Credit_27_11_24:data_element_validation:20261127-170637-783596` |
| terminal & host operations part | TH | `mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-170637-783596` |

## A. v2026-5 rule changes that touch this run

For each rule: run `atl105_kb.py rule <id>`, open an example's test data (and its `test_data_meta` sidecar when there is one), and record against the part in 'Record in': COMPLIANT (the requests meet the rule), NEW_DEFECT (the test data breaks it - give --tc), or NEEDS_SME / NOT_IN_COMPENDIUM when the rule does not decide it.

| # | Rule | Status | About | Rule text | Example test cases | Record in |
|---|---|---|---|---|---|---|
| A1 | CODE-RULE-063 | new | segment 111 | Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88 | main: TC-008853, TC-008854, TC-008855; DE: TC-009733, TC-009734, TC-009735; TH: TC-010758 | main |
| A2 | ELEM-B-RULE-140 | new | segment 111 | Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159 | main: TC-008853, TC-008854, TC-008855; DE: TC-009733, TC-009734, TC-009735; TH: TC-010758 | main |
| A3 | VARINFO-RULE-188 | new | segment 102 | Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81 | main: TC-009594, TC-009595, TC-009596 | main |
| A4 | VARINFO-RULE-167 | new | info table I-032 | Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27 | main: TC-008871, TC-008914, TC-008957; DE: TC-009987 | main |
| A5 | VARINFO-RULE-196 | new | info table I-082 | Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88 | main: TC-008873, TC-008917, TC-008959 | main |
| A6 | VARINFO-RULE-197 | new | info table I-082 | Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88 | main: TC-008873, TC-008917, TC-008959 | main |
| A7 | ADDINFO-RULE-046 | updated | info table I-049 | Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26 | main: TC-008893, TC-008935, TC-008938; DE: TC-009988 | main |
| A8 | ADDINFO-RULE-051 | updated | info table I-049 | MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent (updated v2026-5) pK-31 | main: TC-008893, TC-008935, TC-008938; DE: TC-009988 | main |
| A9 | ADDINFO-RULE-058 | new | info table I-049 | Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31 | main: TC-008893, TC-008935, TC-008938; DE: TC-009988 | main |
| A10 | ADDINFO-RULE-061 | new | info table I-049 | Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33 | main: TC-008893, TC-008935, TC-008938; DE: TC-009988 | main |
| A11 | ADDINFO-RULE-057 | new | info table I-072 | Table 038 received → merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns (new v2026-5) pK-30, pI-78–pI-79 | main: TC-008938, TC-009177, TC-009255 | main |
| A12 | VARINFO-RULE-184 | new | info table I-072 | Subsequent MasterCard/Maestro txn whose original response contained K-038 → Table 072 carries the retained TLID (ans, ≤22, special characters allowed) (new v2026-5) pI-78–pI-79 | main: TC-008938, TC-009177, TC-009255 | main |
| A13 | SEG-RULE-230 | new | segment 112 | Seg 112 -> may carry Transaction Link Action Indicator information. (p12-30) (new v2026-5) | DE: TC-009968 | DE |
| A14 | SEG-RULE-231 | new | segment 112 | Seg 112 -> may carry Merchant Tran ID Indicator information. (p12-30) (new v2026-5) | DE: TC-009968 | DE |
| A15 | SEG-RULE-232 | new | segment 112 | Seg 112 -> may carry Applied Special Service Indicator information. (p12-30) (new v2026-5) | DE: TC-009968 | DE |
| A16 | SEG-RULE-233 | new | segment 112 | Seg 112 -> may carry Voyager Restriction Code Indicator information. (p12-30) (new v2026-5) | DE: TC-009968 | DE |
| A17 | SEG-RULE-234 | new | segment 112 | Seg 112 -> may carry Visa Category Code information. (p12-30) (new v2026-5) | DE: TC-009968 | DE |
| A18 | ADDINFO-RULE-060 | new | info table I-049 | Table 044 Merchant Tran ID echoed only if I-049/25 = Y; ≤95; Moneris ≤15 (new v2026-5) pK-33 | DE: TC-009988 | DE |
| A19 | ADDINFO-RULE-062 | new | info table I-049 | Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y (new v2026-5) pK-33 | DE: TC-009988 | DE |
| A20 | ADDINFO-RULE-063 | new | info table I-049 | Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request; length 001; value ∈ {1 Issuer never approves, 2 cannot approve at this time, 3 data quality/revalidate} (new v2026-5) pK-33–pK-34 | DE: TC-009988 | DE |

Not to check - these new / updated rules name other card brands or networks only: VARINFO-RULE-195.

## B. Points 'to confirm with BUYPASS / SME' that the v2026-5 compendium may answer

None in this run.

## C. Confirm or reject one shown test case per defect group (training labels)

Read the finding in the part's sheet, open the test data at the stated line, and record CONFIRMED (the finding as reported is right) or REJECTED (it is wrong) for that test case, with the defect id of the row and the part's run key. When the row names a compendium basis, cite it with a quote; otherwise cite nothing and explain in --rationale (test design, or a requirement outside the compendium). Groups of awaited client / run-time values (I-xx) and citation checks (Q-xx) are deterministic and need no AI confirmation.

### Main run (main) - run key `mastercard_Credit_27_11_24:main:20261127-170637-783596`

| # | Defect group | Defect id | Test case | Finding | Compendium basis |
|---|---|---|---|---|---|
| C1 | Other negative tests that break a second rule besides the one under test | D-09 | TC-009723 | Table 005 value is not valid: `021` | - |
| C2 | Card read from the chip or stripe, but the card data is only an MMYY expiry | D-13 | TC-009723 | Card Discretionary Block Data is not valid: `1030` | ELEM-A-RULE-010, ELEM-A-RULE-036 |
| C3 | Totals Request does not match the transactions of the flow | D-01 | TC-009226 | The totals do not match the transactions of the flow: `count 00001, amount 00000000, grand total 00000000` | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 |
| C4 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | D-11 | TC-009135 | The Credential on File indicators are missing: `tables sent: 005, 031, 030, 032, 049, 056` | - |
| C5 | 'Different terminal' negative tests use a terminal BUYPASS does not know | C-07 | TC-009719 | The 'different terminal' is a generated value not set up at BUYPASS: `None` | - |
| C6 | Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed | S-05 | TC-009388 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm: `6020` | - |
| C7 | Expected Response Code not stated for a step, or several codes accepted | C-04 | TC-008874 | The test case accepts several Response Codes instead of one: `any of 0, 2` | - |
| C8 | Other points to confirm | S-05 | TC-009226 | The completion of an EMV authorization carries no chip data: `(absent)` | - |
| C9 | Expiry format for stored credentials (entry mode 10) not stated | S-01 | TC-009135 | Expiry format for stored credentials is not stated: `0929` | - |
| C10 | Totals: Authorization Only (AO) bucket after the flow | S-02 | TC-009226 | The Authorization Only step has no AO bucket in the totals: `CC  ` | - |
| C11 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | S-06 | TC-009434 | The totals do not match the transactions of the flow: `count 00001, amount 00000000, grand total 00000000` | - |

### Data element validation part (DE) - run key `mastercard_Credit_27_11_24:data_element_validation:20261127-170637-783596`

| # | Defect group | Defect id | Test case | Finding | Compendium basis |
|---|---|---|---|---|---|
| C1 | Negative tests that break a second rule besides the one under test | D-09 | TC-009749 | Account Number is not valid: `TOTALS REQUEST` | - |
| C2 | Card read from the chip or stripe, but the card data is only an MMYY expiry | D-13 | TC-009743 | Card Discretionary Block Data is not valid: `1029` | ELEM-A-RULE-010, ELEM-A-RULE-036 |
| C3 | The Terminal Identifier is a generated placeholder, yet the test cases are marked ready | C-03 | TC-009739 | Marked 'ready' although the terminal is a placeholder: `ready` | - |
| C4 | Positive boundary test: the value is not at the documented limit or is not a valid value | D-15 | TC-009735 | Information Byte is not valid: `A` | - |
| C5 | Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply | D-02 | TC-009765 | Conditional fields sent although their condition does not apply: `Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant` | ELEM-A-RULE-026, SEG-RULE-016, SEG-RULE-013, ELEM-A-RULE-054 |
| C6 | 'Different terminal' negative tests use a terminal BUYPASS does not know | C-07 | TC-009739 | The 'different terminal' is a generated value not set up at BUYPASS: `AAAAAAAAAAAAAAAAAAAAAAA` | - |
| C7 | Expected Response Code not stated for a step, or several codes accepted | C-04 | TC-009828 | The test case accepts several Response Codes instead of one: `any of 5, 6, B, D, N, W` | - |
| C8 | Other points to confirm | S-05 | TC-009895 | The totals bucket is sent with a count of 00000: `00000` | - |
| C9 | Same request as another test case (difference only on the device / response side) | C-08 | TC-010462 | Same request as TC-010010 (BRDE_TS13_TC23): `expected 1 vs 1` | - |
| C10 | Expiry format for stored credentials (entry mode 10) not stated | S-01 | TC-009987 | Expiry format for stored credentials is not stated: `1229` | - |

### Terminal & host operations part (TH) - run key `mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-170637-783596`

| # | Defect group | Defect id | Test case | Finding | Compendium basis |
|---|---|---|---|---|---|
| C1 | Negative tests that break a second rule besides the one under test | D-09 | TC-010726 | The totals do not match the transactions of the flow: `count 00001, amount 00000000, grand total 00000000` | - |
| C2 | Totals Request does not match the transactions of the flow | D-01 | TC-010722 | The totals do not match the transactions of the flow: `count 00001, amount 00000000, grand total 00000000` | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 |
| C3 | Expected Response Code not stated for a step, or several codes accepted | C-04 | TC-010722 | The test case does not state the expected Response Code: `? (FLAG)` | - |
| C4 | Same request as another test case (difference only on the device / response side) | C-08 | TC-010728 | Same request as TC-010727 (BROP_TS3_TC1): `expected 1 vs 5/6/B/D/N/W` | - |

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

## E. Findings on declared stand-ins (one example per kind)

Open the example's test data and its `test_data_meta` sidecar. 'Reported as I-11 / I-12': the finding only compares the declared stand-in with the test case's placeholder or the original step - record CONFIRMED (--defect I-11 / I-12) when the sidecar declares that field and value, REJECTED when it does not. 'Kept': the check does not depend on the substituted value - record CONFIRMED or REJECTED with the original defect id.

### Main run (main) - run key `mastercard_Credit_27_11_24:main:20261127-170637-783596`

| # | Validator finding | Declared as | Reported as | Findings | Example test case | Field |
|---|---|---|---|---:|---|---|
| E1 | D-09 X_TD_DIFFERS_FROM_TC | awaiting_client_value | I-12 | 190 | TC-008892 | TD-TC-008892.json -> Standard Message Data Segment -> AccountNumber |
| E2 | D-06 X_TD_DIFFERS_FROM_TC | awaiting_client_value | I-12 | 25 | TC-008886 | TD-TC-008886.json -> Standard Message Data Segment -> EncryptedPINBlockData |

### Data element validation part (DE) - run key `mastercard_Credit_27_11_24:data_element_validation:20261127-170637-783596`

| # | Validator finding | Declared as | Reported as | Findings | Example test case | Field |
|---|---|---|---|---:|---|---|
| E1 | D-09 X_TD_DIFFERS_FROM_TC | awaiting_client_value | I-12 | 18 | TC-009743 | TD-TC-009743.json -> Standard Message Data Segment -> AccountNumber |
| E2 | D-06 X_TD_DIFFERS_FROM_TC | awaiting_client_value | I-12 | 3 | TC-009753 | TD-TC-009753.json -> Standard Message Data Segment -> EncryptedPINBlockData |


## Commands

```powershell
python knowledge_base/atl105_kb.py add-finding --run-key <RUN KEY OF THE PART> --tc <TC-ID> --defect <ID|NEW|NONE> --verdict <VERDICT> --rules <RULE-ID> --quote "<words copied from the rule>" --field "<segment -> field>" --observed "<value>" --expected "<value>" --confidence <high|medium|low> --rationale "<why, in one or two sentences>"
python knowledge_base/atl105_kb.py history --run-key <RUN KEY OF THE PART>   # results recorded so far, with their ids
python knowledge_base/atl105_kb.py finalize --run-key mastercard_Credit_27_11_24:main:20261127-170637-783596
```
