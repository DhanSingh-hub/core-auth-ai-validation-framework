# Manual Validation - 5 test cases of the MasterCard Credit run of 27 Nov 2026

Step-by-step guides to check by hand each test case and its test data in the run [mastercard_credit](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/) against BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` - and to confirm or reject what the AI validation reported. The ATL105 text needed for every check is copied into section 11 of each guide with its PDF page and printed page, so the specification does not have to be opened.

**Result:** FAIL 7 · BLOCKED 3 · REVIEW 1.

| Test case | Previous id | Display id | What it tests | Test data | AI result | Can it run as-is? | Guide | ATL105 result (every field) |
|---|---|---|---|---|---|---|---|---|
| TC-009723 | - | BR3_TS175_TC1 | Required field Prompt Code omitted | [TD-TC-009723.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json) | **FAIL** | No - fix the defects first | [TC-009723-Manual-Validation.md](TC-009723-Manual-Validation.md) | [TC-009723.md](../Result_MD_Folder/TC-009723.md) |
| TC-009729 | - | BR3_TS1_TC1 | Variable Information one byte over its documented maximum length (982) | [TD-TC-009729.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json) | **FAIL** | No - fix the defects first | [TC-009729-Manual-Validation.md](TC-009729-Manual-Validation.md) | [TC-009729.md](../Result_MD_Folder/TC-009729.md) |
| TC-009730 | - | BR3_TS11_TC3 | Variable Information Indicator value not in its documented valid values | [TD-TC-009730.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json) | **FAIL** | No - fix the defects first | [TC-009730-Manual-Validation.md](TC-009730-Manual-Validation.md) | [TC-009730.md](../Result_MD_Folder/TC-009730.md) |
| TC-009135 | - | BR3_TS7_TC32 | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-009135.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json) | **FAIL** | No - fix the defects first | [TC-009135-Manual-Validation.md](TC-009135-Manual-Validation.md) | [TC-009135.md](../Result_MD_Folder/TC-009135.md) |
| TC-009388 | - | BR3_TS19_TC4 | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-009388.step1.moto-auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step1.moto-auth-only.json), [TD-TC-009388.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json) | **BLOCKED** | Only after the client / run-time values are filled in | [TC-009388-Manual-Validation.md](TC-009388-Manual-Validation.md) | [TC-009388.md](../Result_MD_Folder/TC-009388.md) |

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

- `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\mastercard_credit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\mastercard_credit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`
- The trained ATL105 validator (`scripts/validate-td-against-atl105-spec.py`) and the extended checks ran on all 839 test cases of the run, so the checks across test cases see every test case; the documents are written for the test cases above.
- Every ATL105 text in the guides was found on its PDF page in `specifications/ATL105/docs/specs/extracted_text_new.txt` (release 2026-4) when the guides were written.

