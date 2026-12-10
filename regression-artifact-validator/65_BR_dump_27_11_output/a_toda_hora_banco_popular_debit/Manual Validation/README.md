# Manual Validation - 5 test cases of the MasterCard Credit run of 27 Nov 2026

Step-by-step guides to check by hand each test case and its test data in the run [a_toda_hora_banco_popular_debit](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/) against BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` - and to confirm or reject what the AI validation reported. The ATL105 text needed for every check is copied into section 11 of each guide with its PDF page and printed page, so the specification does not have to be opened.

**Result:** FAIL 9.

| Test case | Previous id | Display id | What it tests | Test data | AI result | Can it run as-is? | Guide | ATL105 result (every field) |
|---|---|---|---|---|---|---|---|---|
| TC-027103 | - | BR36_TS1_TC3 | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-027103.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/test_data/TD-TC-027103.step1.purchase.json), [TD-TC-027103.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/test_data/TD-TC-027103.step2.reversal.json) | **FAIL** | No - fix the defects first | [TC-027103-Manual-Validation.md](TC-027103-Manual-Validation.md) | [TC-027103.md](../Result_MD_Folder/TC-027103.md) |
| TC-027408 | - | BR36_TS13_TC1 | Required field Product Code sent empty | [TD-TC-027408.json](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/test_data/TD-TC-027408.json) | **FAIL** | No - fix the defects first | [TC-027408-Manual-Validation.md](TC-027408-Manual-Validation.md) | [TC-027408.md](../Result_MD_Folder/TC-027408.md) |
| TC-027213 | - | BR36_TS5_TC33 | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 A Toda Hora Banco Popular Debit card (transaction not supported) -> declined | [TD-TC-027213.json](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/test_data/TD-TC-027213.json) | **FAIL** | No - fix the defects first | [TC-027213-Manual-Validation.md](TC-027213-Manual-Validation.md) | [TC-027213.md](../Result_MD_Folder/TC-027213.md) |
| TC-027101 | - | BR36_TS1_TC1 | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-027101.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/test_data/TD-TC-027101.step1.purchase.json), [TD-TC-027101.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/test_data/TD-TC-027101.step2.reversal.json) | **FAIL** | No - fix the defects first | [TC-027101-Manual-Validation.md](TC-027101-Manual-Validation.md) | [TC-027101.md](../Result_MD_Folder/TC-027101.md) |
| TC-027104 | - | BR36_TS1_TC4 | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-027104.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/test_data/TD-TC-027104.step1.purchase.json), [TD-TC-027104.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/a_toda_hora_banco_popular_debit/test_data/TD-TC-027104.step2.reversal.json) | **FAIL** | No - fix the defects first | [TC-027104-Manual-Validation.md](TC-027104-Manual-Validation.md) | [TC-027104.md](../Result_MD_Folder/TC-027104.md) |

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

The same results in compact form (every segment and field with the ATL105 rule, the AI result and the ATL105 text): [Result_MD_Folder](../Result_MD_Folder/ATL105-TD-Validation-Summary.md). Defect sheets of this package (each defect with the actual and expected test data): [../A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md](../A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md).

## How the results were produced

- `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\a_toda_hora_banco_popular_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\a_toda_hora_banco_popular_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`
- The trained ATL105 validator (`scripts/validate-td-against-atl105-spec.py`) and the extended checks ran on all 253 test cases of the run, so the checks across test cases see every test case; the documents are written for the test cases above.
- Every ATL105 text in the guides was found on its PDF page in `specifications/ATL105/docs/specs/extracted_text_new.txt` (release 2026-4) when the guides were written.

