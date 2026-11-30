# Run 27-11, terminal & host operations part - defects explained simply

This is the easy-read version of [Terminal_Host_Operations_Defect_Sheet.md](Terminal_Host_Operations_Defect_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `mastercard_Credit_27_11_24`, terminal and host operations part, 213 test cases · run key `mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-171107-62a3bc` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

## How to check a defect yourself

1. Open the example's **test data** file at the line given (the link opens it) and find the field named in **Where is the issue**. Its value is the **Actual**; the **Expected** says what it should be.
2. Open the ATL105 specification [BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf) at the **PDF page** given - the page number your PDF viewer shows; the page number printed in the footer is in brackets - and read the quoted sentence or the field definition. Every quoted sentence was found word for word on that page by the tool.
3. Open the [compendium](../../ATL105_Reference_Compendium.pdf) at the page given and read the rule.
4. If the example is right, the other test cases listed under it have the same defect.

Page numbers: the **Check it by hand** lines give pages of the 2026-3 PDF. The validator reads the 2026-4 release, so page numbers inside its own texts (Actual, Expected, What is the issue) are pages of the 2026-4 PDF and are marked '2026-4 PDF p.N'; the printed page in the footer is usually the same in both.

<details><summary>Words used in this sheet (click to open)</summary>

| Word | Meaning |
|---|---|
| Test case (TC) | What a test does and what it expects - one line of `test_cases/test_cases.jsonl`. |
| Test data (TD) | The message a test sends to the BUYPASS host, one file per step in `test_data/`. |
| Step | A test can send several messages: step 1 is usually the original transaction (for example a purchase), step 2 a follow-on (for example the reversal that cancels it). |
| Segment | A block of the message. Segment 100 (Standard Message Data Segment) is in every request; Segment 111 (Variable Information Data Segment) carries numbered information tables. |
| Element / field | One value of the message, numbered and described in ATL105 Chapter 13 (for example Element 12, Card Discretionary Block Data). |
| Table | A numbered piece of information inside Segment 111, described in ATL105 Appendix I (for example Table 005, Point-of-Service Entry Mode: how the card was read). |
| Response Code | The host's answer to a request (approved, declined, ...), Element 83. |
| Reversal / void | A follow-on message that cancels an earlier transaction; it must repeat the original's data. |
| MMYY / YYMM | A card expiry date written month-year (0928 = September 2028) or year-month (2809). |
| Totals Request | A message with the count and amount of the terminal's transactions, per card type. |
| Placeholder / stand-in | A made-up value the generator uses until the client supplies the real one. |
| Validator / AI review | The validator is the automatic ATL105 checker; the AI review is Copilot re-checking the validator's findings against the ATL105 compendium. |

</details>

## Defects at a glance

**3 defects** in 39 test cases of the 213 test cases of this part · priority Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Expected Response Code not stated for a step, or several codes accepted](#p1) | Medium | TC-010723 | 22 | not reviewed - the same finding was sent to BUYPASS / SME on TC-010722 |
| 2 | [The quote cited for p.330 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p2) | Low | TC-010557 | 11 | not reviewed |
| 3 | [The quote cited for p.161 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p3) | Low | TC-010546 | 6 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 22 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 6](Terminal_Host_Operations_Defect_Sheet.md#d6)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-010723** (BROP_TS2_TC8) - Totals Request: Totals for a date before the third most recent date with activity → declined ([test case line 178](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L178)) |
| **Test data** | step 1: [TD-TC-010723.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010723.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 178](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L178)) → `expected_response.response_code (step 1)` |
| **Actual** | `expected_response.response_code (step 1)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 7 = see Element 83; C = see Element 83; E = see Element 83; M = see Element 83; V = see Element 83 for the totals step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

**Note:** the AI review checked this same validator finding on TC-010722 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist TH C3: Opened the definition, both requests and sidecars. The definition does include an outcome class and acceptable codes even though the finding prints ? (FLAG); without host state a single exact code is unresolved, not safely a confirmed missing-code defect. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 21 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010724](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L179) | BROP_TS2_TC9 | Totals Request: Totals with an end-of-day password that does not match the merchant profile → declined |
| [TC-010726](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) | BROP_TS2_TC11 | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined |
| [TC-010727](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L182) | BROP_TS3_TC1 | Totals with Proprietary Data Load Request: Totals with the device's card table version and host discount data |
| [TC-010729](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L184) | BROP_TS4_TC1 | Electronic Mail Request: Retrieve nonproprietary electronic mail |
| [TC-010730](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L185) | BROP_TS4_TC2 | Electronic Mail Request: Retrieve proprietary electronic mail |
| [TC-010731](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L186) | BROP_TS4_TC3 | Electronic Mail Request: Reset the electronic mail status flag |
| [TC-010732](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L187) | BROP_TS4_TC4 | Electronic Mail Request: Submit electronic mail |
| [TC-010737](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L192) | BROP_TS5_TC1 | Proprietary Data Load Request: Retrieve custom receipt text |
| [TC-010738](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L193) | BROP_TS5_TC2 | Proprietary Data Load Request: Retrieve the dynamic card table |
| [TC-010739](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L194) | BROP_TS5_TC3 | Proprietary Data Load Request: Submit site configuration data |
| [TC-010740](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L195) | BROP_TS5_TC4 | Proprietary Data Load Request: Retrieve host discount data after a Totals Response with proprietary data pending |
| [TC-010741](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L196) | BROP_TS5_TC5 | Proprietary Data Load Request: Submit fuel volume data |
| [TC-010747](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L202) | BROP_TS6_TC1 | TransArmor Key Load Request: TransArmor key load |
| [TC-010749](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L204) | BROP_TS7_TC1 | CA Public Key File Load Request: CA public key file load |
| [TC-010752](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L207) | BROP_TS9_TC1 | Downloads (Downline Load Request): Partial Table Load |
| [TC-010753](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L208) | BROP_TS9_TC2 | Downloads (Downline Load Request): Phone Load |
| [TC-010754](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L209) | BROP_TS9_TC3 | Downloads (Downline Load Request): Date and Time Load |
| [TC-010755](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L210) | BROP_TS9_TC4 | Downloads (Downline Load Request): Software Load |
| [TC-010756](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L211) | BROP_TS9_TC5 | Downloads (Downline Load Request): Moneris Key Load |
| [TC-010757](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L212) | BROP_TS9_TC6 | Downloads (Downline Load Request): Table Load with the merchant profile load flag not set → error message block only |
| [TC-010758](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213) | BROP_TS9_TC7 | Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load |

</details>

<a id="p2"></a>

### 2. The quote cited for p.330 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 11 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 8](Terminal_Host_Operations_Defect_Sheet.md#d8)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-010557** (BROP_TS1_TC14) - Device & terminal behaviour: Soft constraint: Device behaviour - Pause Indicator - ATL105 ([test case line 12](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L12)) |
| **Test data** | no test data file (the test case has no request) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 12](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L12)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = p.330: "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." for p.330. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 10 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010567](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L22) | BROP_TS1_TC22 | Device & terminal behaviour: Ordering: Ordering check: Expiration Date |
| [TC-010588](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L43) | BROP_TS1_TC43 | Device & terminal behaviour: Device checkpoint: Device behaviour - 12 checks - ATL105 [about 'BUYPASS Card Type appears when Prompt Code 904'] |
| [TC-010594](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L49) | BROP_TS1_TC49 | Device & terminal behaviour: Device checkpoint: Device behaviour - 2 checks - ATL105 [in General Retail · attended POS] |
| [TC-010613](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L68) | BROP_TS1_TC68 | Device & terminal behaviour: Device checkpoint: Device behaviour - 7 checks - ATL105 |
| [TC-010615](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L70) | BROP_TS1_TC70 | Device & terminal behaviour: Device checkpoint: Device behaviour - CA Public Key File Block - ATL105 |
| [TC-010625](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L80) | BROP_TS1_TC80 | Device & terminal behaviour: Device checkpoint: Device behaviour - Terminal Display /Printer Message - ATL105 |
| [TC-010638](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L93) | BROP_TS1_TC93 | Device & terminal behaviour: Device checkpoint: Terminal / device certification - 10 checks - ATL105 |
| [TC-010671](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L126) | BROP_TS1_TC126 | Device & terminal behaviour: Device checkpoint: Terminal / device certification - 2 checks - ATL105 [about 'Terminal Capability values must be populated'] |
| [TC-010707](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L162) | BROP_TS1_TC162 | Device & terminal behaviour: Device checkpoint: Terminal / device certification - Terminal Display Communications Message - ATL105 |
| [TC-010710](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L165) | BROP_TS1_TC165 | Device & terminal behaviour: Device checkpoint: Terminal / device certification - 'For TA-VE, EDATA is processor code, colon, Encrypted' - ATL105 |

</details>

<a id="p3"></a>

### 3. The quote cited for p.161 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** Low · **Defect id:** Q-02 / QUOTE_PAGE_DRIFT · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 8](Terminal_Host_Operations_Defect_Sheet.md#d8)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-010546** (BROP_TS1_TC1) - Device & terminal behaviour: Store and Forward blocking window → no off-line approval inside the window ([test case line 1](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L1)) |
| **Test data** | no test data file (the test case has no request) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 1](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L1)) → `spec_basis[5]` |
| **Actual** | `spec_basis[5]` = p.161: "The following credit cards are supported for EMV processing: ... MasterCard" |
| **Expected** | Cite p.160 instead of p.161. |
| **What is the issue** | The test case quotes "The following credit cards are supported for EMV processing: ... MasterCard" for p.161. Found on a neighbouring page, not the cited one (p.160). |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010547](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L2) | BROP_TS1_TC2 | Device & terminal behaviour: Return/Refund disabled → not offered at the device |
| [TC-010548](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L3) | BROP_TS1_TC3 | Device & terminal behaviour: Void/Reversal disabled → not offered at the device |
| [TC-010550](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L5) | BROP_TS1_TC4 | Device & terminal behaviour: Preauthorization disabled → not offered at the device |
| [TC-010560](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L15) | BROP_TS1_TC5 | Device & terminal behaviour: Before the first successful Table Load every transaction except downline loads is refused at the device |
| [TC-010561](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L16) | BROP_TS1_TC6 | Device & terminal behaviour: Local totals grouped by Card Label; Authorization only and stored value buckets kept out of the grand total |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-171107-62a3bc` (validated 2026-11-27T17:11, status `finalized`).
- Only defects are listed. Not listed here: 4 points to confirm with BUYPASS / SME (14 test cases), 4 kinds of value awaited from the client or at run time (12 test cases), 1 finding the AI review checked and rejected (1 test case), 32 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Terminal_Host_Operations_Defect_Sheet.md](Terminal_Host_Operations_Defect_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-171107-62a3bc`
