# Manual Validation - 5 test cases of the MasterCard Credit run of 24 Nov 2026

Step-by-step guides to check by hand each test case and its test data in the run [run_set_24_11_mastercard](../../run_set_24_11_mastercard/) against BUYPASS Platform ATL105 Message Format Specifications, release 2026-5 (November 06, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 (1).pdf` - and to confirm or reject what the AI validation reported. The ATL105 text needed for every check is copied into section 11 of each guide with its PDF page and printed page, so the specification does not have to be opened.

**Result:** FAIL 16 · BLOCKED 3.

| Test case | Previous id | Display id | What it tests | Test data | AI result | Can it run as-is? | Guide | ATL105 result (every field) |
|---|---|---|---|---|---|---|---|---|
| TC-000219 | - | BR1_TS5_TC18 | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-000219.step1.purchase.json](../../run_set_24_11_mastercard/test_data/TD-TC-000219.step1.purchase.json), [TD-TC-000219.step2.reversal.json](../../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json) | **FAIL** | No - fix the defects first | [TC-000219-Manual-Validation.md](TC-000219-Manual-Validation.md) | [TC-000219.md](../Result_MD_Folder/TC-000219.md) |
| TC-000271 | - | BR1_TS6_TC25 | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-000271.step1.purchase.json](../../run_set_24_11_mastercard/test_data/TD-TC-000271.step1.purchase.json), [TD-TC-000271.step2.reversal.json](../../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json) | **FAIL** | No - fix the defects first | [TC-000271-Manual-Validation.md](TC-000271-Manual-Validation.md) | [TC-000271.md](../Result_MD_Folder/TC-000271.md) |
| TC-000949 | - | BR1_TS11_TC1 | Required field EMV Chip Data Length sent empty | [TD-TC-000949.json](../../run_set_24_11_mastercard/test_data/TD-TC-000949.json) | **FAIL** | No - fix the defects first | [TC-000949-Manual-Validation.md](TC-000949-Manual-Validation.md) | [TC-000949.md](../Result_MD_Folder/TC-000949.md) |
| TC-000952 | - | BR1_TS175_TC1 | Required field Prompt Code omitted | [TD-TC-000952.json](../../run_set_24_11_mastercard/test_data/TD-TC-000952.json) | **FAIL** | No - fix the defects first | [TC-000952-Manual-Validation.md](TC-000952-Manual-Validation.md) | [TC-000952.md](../Result_MD_Folder/TC-000952.md) |
| TC-000954 | - | BR1_TS147_TC2 | Product Code contains a character outside its character type (N) | [TD-TC-000954.json](../../run_set_24_11_mastercard/test_data/TD-TC-000954.json) | **FAIL** | No - fix the defects first | [TC-000954-Manual-Validation.md](TC-000954-Manual-Validation.md) | [TC-000954.md](../Result_MD_Folder/TC-000954.md) |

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

The same results in compact form (every segment and field with the ATL105 rule, the AI result and the ATL105 text): [Result_MD_Folder](../Result_MD_Folder/ATL105-TD-Validation-Summary.md). Defect sheets of this package (each defect with the actual and expected test data): [../MasterCard_Credit_Defect_Demo_Sheet.md](../MasterCard_Credit_Defect_Demo_Sheet.md).

## How the results were produced

- `python knowledge_base/atl105_kb.py validate-run --run core-auth-ai-validation-framework/regression-artifact-validator/run_set_24_11_mastercard`
- The trained ATL105 validator (`scripts/validate-td-against-atl105-spec.py`) and the extended checks ran on all 973 test cases of the run, so the checks across test cases see every test case; the documents are written for the test cases above.
- Every ATL105 text in the guides was found on its PDF page in `specifications/ATL105/docs/specs/extracted_text_new.txt` (release 2026-5) when the guides were written.

