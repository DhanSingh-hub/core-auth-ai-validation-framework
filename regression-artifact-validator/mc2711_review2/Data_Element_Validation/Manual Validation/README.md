# Manual Validation - 2 test cases of the MasterCard Credit run of 27 Nov 2026

Step-by-step guides to check by hand each test case and its test data in the run [data_element_validation](../../../mastercard_Credit_27_11_24/data_element_validation/) against BUYPASS Platform ATL105 Message Format Specifications, release 2026-5 (November 06, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 (1).pdf` - and to confirm or reject what the AI validation reported. The ATL105 text needed for every check is copied into section 11 of each guide with its PDF page and printed page, so the specification does not have to be opened.

**Result:** FAIL 14 · BLOCKED 2 · REVIEW 1.

| Test case | Previous id | Display id | What it tests | Test data | AI result | Can it run as-is? | Guide | ATL105 result (every field) |
|---|---|---|---|---|---|---|---|---|
| TC-009749 | - | BRDE_TS1_TC17 | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-009749.json](../../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json) | **FAIL** | No - fix the defects first | [TC-009749-Manual-Validation.md](TC-009749-Manual-Validation.md) | [TC-009749.md](../Result_MD_Folder/TC-009749.md) |
| TC-009805 | - | BRDE_TS1_TC93 | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-009805.json](../../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json) | **FAIL** | No - fix the defects first | [TC-009805-Manual-Validation.md](TC-009805-Manual-Validation.md) | [TC-009805.md](../Result_MD_Folder/TC-009805.md) |

## How to validate a test case by hand

1. Open the guide in preview (right-click → Open Preview) and its test data file(s) next to it.
2. **Section 1** - what the test case does: objective, steps, Prompt Codes and expected Response Codes.
3. **Section 2** - the manual validation path: the checks in order.
4. **Section 3** - how every value was generated (the `method` and generator note recorded in the test case) and what is still missing before the test can run.
5. **Section 4** - every field of every segment: compare the value in the file with the ATL105 rule and tick **Your check**. The ATL105 text behind each rule is in **section 11**.
6. **Section 5** - recalculate the segment lengths, the card check digit and the expiry.
7. **Sections 6-8** - links between steps, expected Response Codes and the ATL105 text the test case quotes.
8. **Section 9** - confirm or reject each finding with its *How to confirm by hand* steps; **section 10** - checks across all test cases of the run.
9. **Section 12** - sign off.

The same results in compact form (every segment and field with the ATL105 rule, the AI result and the ATL105 text): [Result_MD_Folder](../Result_MD_Folder/ATL105-TD-Validation-Summary.md). Defect sheets of this package (each defect with the actual and expected test data): [../Data_Element_Validation_Defect_Sheet.md](../Data_Element_Validation_Defect_Sheet.md).

## How the results were produced

- `python knowledge_base/atl105_kb.py validate-run --run mastercard_Credit_27_11_24 --out mc2711_review2 --compare-to run_set_24_11_mastercard:main:20261125-183353-e77f1d`
- The trained ATL105 validator (`scripts/validate-td-against-atl105-spec.py`) and the extended checks ran on all 805 test cases of the run, so the checks across test cases see every test case; the documents are written for the test cases above.
- Every ATL105 text in the guides was found on its PDF page in `specifications/ATL105/docs/specs/extracted_text_new.txt` (release 2026-5) when the guides were written.

