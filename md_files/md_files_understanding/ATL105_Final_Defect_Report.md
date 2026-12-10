# ATL105 Final Defect Report — full_run Nov 30

| Item | Value |
|---|---|
| Run checked | [full_run Nov 30](<../full_run Nov 30>) — 99 BRs and the shared Data Element Validation and Terminal & Host Operations parts: 38,458 test cases, 61,856 test data files |
| References | ① BUYPASS Platform ATL105 Message Format Specifications [2026-4](<../../Documents/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf>) (730 pages, October 09, 2026); every quote also gives its page in [2026-3](<../../Documents/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf>) (722 pages)<br>② [ATL105 Reference Compendium](<../../Documents/core-auth-ai-validation-framework/regression-artifact-validator/ATL105_Reference_Compendium.pdf>) v2026-5 (294 pages, 847 rules; the retired VARINFO-RULE-063 and VARINFO-RULE-160 are not used) |
| How it was checked | (1) The project's ATL105 validator on every test case and test data file (read-only, nothing recorded); (2) every validator finding re-checked against both references for the BR's card program; (3) independent checks of every request against both references: Card Types, Prompt Codes, supported transactions, entry modes, Variable Information tables, Credential on File, PIN, follow-on matching, Local Date and Time, totals labels and arithmetic |
| Citations | 53 different ATL105 spec quotes and 41 different compendium quotes (54 and 44 quote lines, as counted by the check), each copied word for word from its page or rule and verified with the knowledge base (`atl105_kb.py check-citations`: no problem) |
| Data | [All defect instances (CSV)](ATL105_Final_Defect_Instances.csv) - one row per affected step, with field, actual and expected value |
| Supersedes | ATL105_Full_Run_Defect_Report.md, ATL105_Full_Run_Defect_Details_by_BR.md, ATL105_Full_Run_Compendium_Defect_Report.md, ATL105_Full_Run_Compendium_Defect_Details_by_BR.md (and their CSV files) - this report merges both and corrects them (section 8) |
| Not done | No host transactions were executed; fleet rules of the Petroleum Industry Processing Specifications were not checked |

## 1. Summary

- **19 defect types**, affecting **18,678 of 38,458 test cases** in 101 of 101 parts; **13,522** of them have a High or Medium defect (the rest only Low-severity issues: citations, response codes, Local Date and Time).
- **13 defect types are confirmed by both references**, and DF-06 by both for its cancellations. **5 can be confirmed only from the ATL105 specification:** DF-08, DF-10 and DF-17 rest on chapters the compendium does not cover, and DF-14 and DF-16 compare the test cases with their own citations and rule checks (3,675 test cases have only such defects).
- **The real defects are card-program errors that the validator does not report:** PINless requests that are not PINless (DF-01), wrong Card Types (DF-02 to DF-04), wrong totals labels and amounts (DF-05, DF-09), unsupported transactions expected to be approved (DF-06), Credential on File on programs that cannot use it (DF-07) and keyed PINless tests (DF-08).
- **The validator's findings:** 11,392 valid, 53,047 false positives, 5,243 invalid as reported, 25,093 to confirm, 209 kept without re-check; 179,661 are not defects. The largest false-positive group is "Prompt Code Card Type is not 020 (Credit)": the validator checks every BR as if it were MasterCard Credit.
- **24 kinds of points need BUYPASS / SME confirmation** (section 6).

| ID | Defect | Severity | ATL105 spec | Compendium | BRs | TCs | Test data files |
|---|---|---|---|---|---:|---:|---:|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | App. I-14, 13-87 | VARINFO-RULE-035, ELEM-B-RULE-016 | 17 | 4,755 | 6,251 |
| DF-02 | eWIC BRs (Nevada, Kentucky, ACS WIC) send the EBT food stamp Card Type 073 instead of the eWIC Card Type 086 | High | 10.5.5.2 | App. C, App. E (086) | 3 | 1,107 | 1,626 |
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | App. E | CODE-RULE-003, App. E | 8 | 2,986 | 4,584 |
| DF-04 | STAR Signature Debit requests send Card Type 001 (BUYPASS fleet) | High | App. E | CODE-RULE-008, ELEM-A-RULE-085 | 1 | 205 | 205 |
| DF-05 | Totals Request uses the Card Label of another program | Medium | 13-32/33, 10.5.5.5 | ELEM-A-RULE-039, SEG-RULE-057 | 14 | 786 | 786 |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 10.2.2-10.9.2, App. G | only the cancellations: App. G (S) | 67 | 393 | 393 |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | App. J note 2 | CODE-RULE-024, VARINFO-RULE-057 | 74 | 3,194 | 5,060 |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 10.3.1, 10.2.1.4 | not covered | 17 | 1,056 | 1,430 |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 9.2, App. G | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058 | 64 | 604 | 604 |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 10.1.8.2, 10.2.5.2, 10.7.6 | not covered (only MMYY for keyed, ELEM-A-RULE-036) | 30 | 2,080 | 2,720 |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 13-31 (Element 12) | ELEM-A-RULE-010 | 25 | 1,381 | 1,390 |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | App. J | CODE-RULE-023 | 39 | 59 | 59 |
| DF-13 | Approved Purchase / Authorization Only step accepts several Response Codes | Low | 13-64 (Element 83) | ELEM-A-RULE-090 | 4 | 39 | - (test case level) |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | test case quotes vs PDF pages | not applicable | 101 | 4,569 | - (test case level) |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 13-28 (Element 5) | ELEM-A-RULE-025 | 26 | 77 | 77 |
| DF-16 | Test data does not meet the test case's own rule check | Low | test case's own rule check | not applicable | 3 | 121 | 170 |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 11.1 (Segment 103) | not covered | 13 | 13 | - (test case level) |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 13-48 (Element 49) | ELEM-A-RULE-066 | 80 | 3,832 | 4,354 |
| DF-19 | Subsequent Credential on File transaction without Table 049 sub-table 02 (Transaction Initiation Indicator) | Medium | App. I-40 | VARINFO-RULE-098 | 2 | 2 | 2 |

## 2. Defects per BR

**Defects** = defect types (DF-xx) in the BR, split by severity; **In compendium too** = how many of them the compendium also confirms; **DF IDs** = the defect numbers (01 = DF-01); **To confirm** = kinds of open points (section 6); **Rejected** = validator findings of the BR that are false positives or invalid as reported. Appendix A lists every affected test case.

| # | BR | Card Type sent | TCs | Defects | High | Medium | Low | In compendium too | TCs affected | DF IDs | To confirm | Rejected |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | A Toda Hora Banco Popular Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 2 | A Toda Hora Banco Popular EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 3 | A Toda Hora Banco Popular PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 4 | A Toda Hora Global Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 5 | A Toda Hora Global EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 6 | A Toda Hora Global PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 7 | Accel Debit | 011 | 446 | 4 | 2 | 0 | 2 | 2 | 122 | 06, 09, 14, 18 | 8 | 759 |
| 8 | Accel PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 9 | Acormida (BP PayPoint) Fleet | 001 | 378 | 6 | 2 | 2 | 2 | 5 | 115 | 07, 09, 12, 14, 15, 18 | 10 | 700 |
| 10 | ACS Direct EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 11 | ACS WIC EBT | 073 | 372 | 7 | 4 | 1 | 2 | 5 | 371 | 02, 05, 06, 07, 09, 14, 18 | 8 | 638 |
| 12 | Alliance Data Systems Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 13 | American Express Credit | 020 | 811 | 5 | 1 | 1 | 3 | 4 | 177 | 09, 11, 13, 14, 18 | 6 | 1,556 |
| 14 | Bank of America Direct Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 15 | Bank of America Direct PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 16 | Bank of America PayPoint Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 17 | Bank of America PayPoint PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 18 | Bank of America/Deluxe EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 19 | BUYCheck Check | 041 | 177 | 3 | 2 | 0 | 1 | 2 | 56 | 06, 07, 14 | 4 | 199 |
| 20 | BUYPASS Fleet | 001 | 380 | 6 | 2 | 2 | 2 | 5 | 119 | 07, 09, 12, 14, 15, 18 | 9 | 702 |
| 21 | Car Care Proprietary | 050 | 373 | 7 | 3 | 2 | 2 | 6 | 373 | 03, 07, 09, 12, 14, 15, 18 | 7 | 769 |
| 22 | Cardlock (BP PayPoint) Fleet | 001 | 378 | 6 | 2 | 2 | 2 | 5 | 115 | 07, 09, 12, 14, 15, 18 | 10 | 700 |
| 23 | Certegy Check | 041 | 177 | 3 | 2 | 0 | 1 | 2 | 56 | 06, 07, 14 | 3 | 199 |
| 24 | Citi Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 25 | Comdata Corporation Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 26 | COMDATA Fleet Fleet | 001 | 368 | 5 | 2 | 1 | 2 | 4 | 109 | 07, 09, 12, 14, 18 | 7 | 689 |
| 27 | ConnectPay Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 28 | ConnectPay PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 29 | Credit Union 24-FID Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 30 | Credit Union 24-FID PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 31 | Deluxe EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 32 | Discover Network Credit | 020 | 820 | 5 | 1 | 1 | 3 | 4 | 182 | 09, 11, 13, 14, 18 | 7 | 1,562 |
| 33 | ECA/ TeleCheck Service Check | 041 | 178 | 5 | 3 | 1 | 1 | 4 | 177 | 03, 05, 06, 07, 14 | 2 | 192 |
| 34 | ECA/TeleCheck Debit Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 35 | EDS EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 36 | ESI Loyalty (Canada) Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 37 | Everywhere Gift Card Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 38 | First Data Loyalty solutions Loyalty | 040 | 234 | 4 | 2 | 0 | 2 | 2 | 126 | 06, 09, 14, 16 | 3 | 366 |
| 39 | First Data Standard Gift Card Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 40 | Fleet One Fleet | 001 | 329 | 7 | 3 | 2 | 2 | 6 | 329 | 03, 07, 09, 12, 14, 15, 18 | 7 | 590 |
| 41 | FleetCor Fleet | 001 | 329 | 6 | 2 | 2 | 2 | 5 | 108 | 07, 09, 12, 14, 15, 18 | 8 | 590 |
| 42 | Fleetcor2 Fleet | 001 | 378 | 6 | 2 | 2 | 2 | 5 | 115 | 07, 09, 12, 14, 15, 18 | 10 | 700 |
| 43 | Gascard Fleet | 001 | 378 | 7 | 3 | 2 | 2 | 6 | 378 | 03, 07, 09, 12, 14, 15, 18 | 9 | 700 |
| 44 | HRS Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 45 | HSBC Direct Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 46 | HSBC PayPoint Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 47 | InComm Stored Value | 078 | 555 | 7 | 3 | 2 | 2 | 4 | 234 | 05, 06, 07, 09, 10, 14, 18 | 6 | 939 |
| 48 | Interlink Debit | 011 | 413 | 4 | 2 | 0 | 2 | 2 | 114 | 06, 09, 14, 18 | 7 | 13 |
| 49 | Interlink PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 50 | Jeanie Direct Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 51 | Jeanie Direct PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 52 | Kentucky EBT | 073 | 372 | 7 | 4 | 1 | 2 | 5 | 371 | 02, 05, 06, 07, 09, 14, 18 | 8 | 638 |
| 53 | LML Check Service Check | 041 | 177 | 3 | 2 | 0 | 1 | 2 | 56 | 06, 07, 14 | 4 | 199 |
| 54 | Lockheed Martin INS EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 55 | Maestro Direct Debit | 011 | 424 | 4 | 2 | 0 | 2 | 2 | 117 | 06, 09, 14, 18 | 7 | 13 |
| 56 | Maestro Direct PINless POS Debit | 001, 020 | 288 | 8 | 4 | 2 | 2 | 4 | 288 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 243 |
| 57 | MasterCard Credit | 020 | 839 | 7 | 1 | 3 | 3 | 6 | 180 | 09, 11, 12, 13, 14, 18, 19 | 6 | 20 |
| 58 | MasterCard Fleet | 080 | 559 | 7 | 1 | 4 | 2 | 5 | 171 | 09, 10, 11, 12, 14, 15, 18 | 7 | 847 |
| 59 | Moneris (Canada) Credit | 020 | 476 | 7 | 1 | 3 | 3 | 4 | 360 | 09, 10, 11, 12, 14, 16, 18 | 5 | 12 |
| 60 | NetSpend Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 61 | Nevada EBT | 073 | 372 | 7 | 4 | 1 | 2 | 5 | 371 | 02, 05, 06, 07, 09, 14, 18 | 8 | 638 |
| 62 | Northeast Coalition of States EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 63 | NYCE Debit | 011 | 412 | 4 | 2 | 0 | 2 | 2 | 113 | 06, 09, 14, 18 | 7 | 708 |
| 64 | NYCE PINless POS Debit | 001, 020 | 280 | 8 | 4 | 2 | 2 | 4 | 280 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 236 |
| 65 | Optis (Omaha) Cycle Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 66 | Optis (Omaha) Cycle PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 67 | Optum Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 68 | PayPoint Check | 041 | 177 | 3 | 2 | 0 | 1 | 2 | 56 | 06, 07, 14 | 4 | 199 |
| 69 | PayPoint Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 70 | PULSE Debit | 011 | 412 | 4 | 2 | 0 | 2 | 2 | 113 | 06, 09, 14, 18 | 7 | 708 |
| 71 | PULSE PINless POS Debit | 001, 020 | 280 | 8 | 4 | 2 | 2 | 4 | 280 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 236 |
| 72 | Safeway Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 73 | Shazam Debit | 011 | 412 | 4 | 2 | 0 | 2 | 2 | 113 | 06, 09, 14, 18 | 7 | 708 |
| 74 | Shazam PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 75 | Sinclair Proprietary | 050 | 373 | 7 | 3 | 2 | 2 | 6 | 373 | 03, 07, 09, 12, 14, 15, 18 | 7 | 769 |
| 76 | Southern Alliance of States EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 77 | STAR Debit | 011 | 447 | 4 | 2 | 0 | 2 | 2 | 122 | 06, 09, 14, 18 | 8 | 760 |
| 78 | STAR PINless POS Debit | 001, 020 | 280 | 8 | 4 | 2 | 2 | 4 | 280 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 236 |
| 79 | STAR Signature Debit Signature Debit | 020, 001 | 447 | 7 | 3 | 2 | 2 | 4 | 427 | 04, 06, 09, 10, 11, 14, 18 | 5 | 222 |
| 80 | Stored Value Systems Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 81 | Sun Oil Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 82 | Texaco Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 8 | 769 |
| 83 | The Home Depot Gift Card Stored Value | 078 | 542 | 7 | 3 | 2 | 2 | 4 | 228 | 05, 06, 07, 09, 10, 14, 18 | 7 | 926 |
| 84 | Transactive EBT (Illinois) EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 85 | Transactive EBT (Texas) EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 86 | Unocal Corporation Proprietary | 050 | 373 | 7 | 3 | 2 | 2 | 6 | 373 | 03, 07, 09, 12, 14, 15, 18 | 7 | 769 |
| 87 | Valero Fleet | 070 | 378 | 6 | 2 | 2 | 2 | 5 | 119 | 07, 09, 12, 14, 15, 18 | 9 | 700 |
| 88 | Valero Proprietary | 050 | 373 | 6 | 2 | 2 | 2 | 5 | 122 | 07, 09, 12, 14, 15, 18 | 7 | 769 |
| 89 | Visa Credit | 020 | 844 | 7 | 1 | 3 | 3 | 6 | 184 | 09, 11, 12, 13, 14, 18, 19 | 6 | 1,549 |
| 90 | Voyager Fleet | 001 | 472 | 6 | 3 | 1 | 2 | 5 | 472 | 03, 07, 09, 14, 15, 18 | 8 | 809 |
| 91 | Walmart MDEX EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 10 | 639 |
| 92 | Wells Fargo Direct Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 93 | Wells Fargo Direct PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 94 | Wells Fargo PayPoint Debit | 011 | 253 | 5 | 2 | 1 | 2 | 3 | 70 | 06, 09, 12, 14, 18 | 6 | 450 |
| 95 | Wells Fargo PayPoint PINless POS Debit | 001, 020 | 279 | 8 | 4 | 2 | 2 | 4 | 279 | 01, 06, 07, 08, 10, 11, 14, 18 | 6 | 234 |
| 96 | Western States EBT Association EBT | 073 | 365 | 4 | 2 | 1 | 1 | 2 | 74 | 06, 07, 14, 17 | 8 | 639 |
| 97 | WEX ISO Fleet | 001 | 379 | 6 | 2 | 2 | 2 | 5 | 119 | 07, 09, 12, 14, 15, 18 | 10 | 701 |
| 98 | WEX OTR Fleet Fleet | 001 | 349 | 6 | 2 | 2 | 2 | 5 | 110 | 07, 09, 12, 14, 15, 18 | 9 | 617 |
| 99 | Wright Express Fleet | 001 | 525 | 6 | 3 | 1 | 2 | 5 | 525 | 03, 07, 09, 14, 15, 18 | 9 | 931 |
| 100 | Shared part: Data Element Validation | 041, 020, 001 | 928 | 4 | 0 | 2 | 2 | 2 | 757 | 11, 12, 14, 16 | 3 | 383 |
| 101 | Shared part: Terminal & Host Operations | 020 | 199 | 1 | 0 | 0 | 1 | 0 | 11 | 14 | 2 | 3 |

Totals: 38,458 test cases, 18,678 affected; 58,290 validator findings rejected.

## 3. Defects

### DF-01 · PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet)

**Severity:** High · **Scope:** 17 BR(s), 4,755 test case(s), 6,251 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** ATL105 makes Table 021 (Settlement Data Acceptance Flag) the marker of a PINless request. None of the 6,251 requests of the 17 PINless BRs sends Table 021 - no request in the whole run does - so BUYPASS would process them as ordinary credit (Card Type 020) or fleet (Card Type 001) transactions and the PINless debit path is never tested. In addition 3,293 requests use Card Type 001 (BUYPASS fleet, a "client example" in the generator's own provenance), which never identifies a debit card.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.563** (printed Appendix I-14; ATL105 2026-3, PDF p.556): “This field is mandatory for requests in which the POS device will accept PINless debit in request and Settlement Data in response.”
- **ATL105 2026-4, PDF p.427** (printed 13-87; ATL105 2026-3, PDF p.420): “When Element No. 111 (Variable Information Indicator) has a value of 021 (Settlement Data Acceptance Flag), the transaction will be processed as PINless.”
- **ATL105 2026-4, PDF p.521** (printed Appendix E-4; ATL105 2026-3, PDF p.514): “001 BUYPASS fleet Fleet”

**ATL105 Reference Compendium v2026-5:**

- **VARINFO-RULE-035** (compendium p.258): “Request accepting PINless debit + Settlement Data in response → Table 021 present (len 001)”
- **ELEM-B-RULE-016** (compendium p.210): “111 = 021 (Settlement Data Acceptance Flag) present Transaction is processed as PINless”
- **CODE-RULE-003** (compendium p.291): “Financial Prompt Code (El. 78) = 1-char Transaction Type (App. G) + 3-digit Card Type from Financial Prompt table (App. E 2b) → 4 characters total.”
- **compendium p.274**: “001 BUYPASS fleet Fleet”
- **ADDINFO-RULE-026** (compendium p.264): “CNP PINless eComm/mCommerce presented as credit, processed as debit and approved → Table 018 = 011”

| Card Type sent | Requests |
|---|---:|
| 001 | 3,293 |
| 020 | 2,907 |
| (empty - negative test) | 34 |
| AAAA (negative test) | 17 |

**Example:** A Toda Hora Banco Popular PINless POS Debit — [TC-027414](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl#L1>), step 1, file [TD-TC-027414.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027414.json>)<br>• Field: `Segment 111 -> Table 021 / Segment 100 -> PromptCode.CardType`<br>• Actual: `Table 021 not sent; Card Type 001` → Expected: `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presented - never 001 (BUYPASS fleet)`

**Fix:** Send Table 021 = 1 or 2 on every PINless request and never Card Type 001. ATL105 shows PINless requests "presented as credit" (ADDINFO-RULE-026); BUYPASS to confirm the Card Type of a card-present PINless request (section 6).

**BRs (test cases):** Maestro Direct PINless POS Debit (288), NYCE PINless POS Debit (280), PULSE PINless POS Debit (280), STAR PINless POS Debit (280), A Toda Hora Banco Popular PINless POS Debit (279), A Toda Hora Global PINless POS Debit (279), Accel PINless POS Debit (279), Bank of America Direct PINless POS Debit (279), Bank of America PayPoint PINless POS Debit (279), ConnectPay PINless POS Debit (279), Credit Union 24-FID PINless POS Debit (279), Interlink PINless POS Debit (279), Jeanie Direct PINless POS Debit (279), Optis (Omaha) Cycle PINless POS Debit (279), Shazam PINless POS Debit (279), Wells Fargo Direct PINless POS Debit (279), Wells Fargo PayPoint PINless POS Debit (279)

### DF-02 · eWIC BRs (Nevada, Kentucky, ACS WIC) send the EBT food stamp Card Type 073 instead of the eWIC Card Type 086

**Severity:** High · **Scope:** 3 BR(s), 1,107 test case(s), 1,626 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** Nevada (74) and Kentucky (75) are the eWIC authorizers and ACS WIC (83) the WIC authorizer of ATL105. Their tests send every request with Card Type 073 (EBT food stamps), although ATL105 defines eWIC Prompt Codes with Card Type 086.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.120** (printed 10-41; ATL105 2026-3, PDF p.118): “These specifications support the following eWIC Authorizers: eWIC Nevada (74), eWIC Kentucky (75), and ACS® WIC (83).”
- **ATL105 2026-4, PDF p.120** (printed 10-41; ATL105 2026-3, PDF p.118): “3086 eWIC Authorization S086 eWIC Authorization Cancellation E086 eWIC Balance Inquiry 0086 eWIC Purchase Completion 8086 eWIC Purchase Reversal/Void”
- **ATL105 2026-4, PDF p.521** (printed Appendix E-4; ATL105 2026-3, PDF p.514): “073 EBT food stamps EBT”

**ATL105 Reference Compendium v2026-5:**

- **compendium p.271**: “74 Nevada eWIC 75 Kentucky eWIC”
- **compendium p.271**: “83 ACS® WIC WIC”
- **compendium p.273**: “086 eWIC EBT”
- **ELEM-A-RULE-040** (compendium p.80): “Card Type (14) AN3 must be a valid Appendix E code; sent as last 3 chars of 4-char Prompt Code (financial) or as 3-char Prompt Code (special).”

**Compendium:** the compendium lists 086 in Appendix E's Table Load list (2a) but not in the financial Prompt Code list (2b); the eWIC Prompt Codes themselves are in ATL105 Section 10.5.5.2 (quoted above).

**Example:** ACS WIC EBT — [TC-047446](<../full_run Nov 30/acs_wic_ebt/test_cases/test_cases.jsonl#L1>), step 1, file [TD-TC-047446.json](<../full_run Nov 30/acs_wic_ebt/test_data/TD-TC-047446.json>)<br>• Field: `Segment 100 -> PromptCode.CardType`<br>• Actual: `073` → Expected: `086 (eWIC)`

**Fix:** Send the eWIC Prompt Codes (3086, S086, E086, 0086, 8086) for these three BRs.

**BRs (test cases):** ACS WIC EBT (369), Kentucky EBT (369), Nevada EBT (369)

### DF-03 · Card Type of another program although Appendix E lists the program's own code

**Severity:** High · **Scope:** 8 BR(s), 2,986 test case(s), 4,584 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** The generator gives every fleet BR Card Type 001, every proprietary BR 050 (Valero) and every check BR 041 (Certegy). For these eight programs Appendix E lists their own Card Type, so the requests identify the wrong card program.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.521** (printed Appendix E-4; ATL105 2026-3, PDF p.514): “071 Fleet One Fleet”
- **ATL105 2026-4, PDF p.521** (printed Appendix E-4; ATL105 2026-3, PDF p.514): “060 Voyager℠ Fleet”
- **ATL105 2026-4, PDF p.521** (printed Appendix E-4; ATL105 2026-3, PDF p.514): “059 Wright Express Fleet”
- **ATL105 2026-4, PDF p.522** (printed Appendix E-5; ATL105 2026-3, PDF p.515): “081 Fuelman/Gascard® Fleet”
- **ATL105 2026-4, PDF p.521** (printed Appendix E-4; ATL105 2026-3, PDF p.514): “061 Car Care One Proprietary”
- **ATL105 2026-4, PDF p.522** (printed Appendix E-5; ATL105 2026-3, PDF p.515): “084 Sinclair® Proprietary”
- **ATL105 2026-4, PDF p.522** (printed Appendix E-5; ATL105 2026-3, PDF p.515): “077 Unocal Proprietary”
- **ATL105 2026-4, PDF p.521** (printed Appendix E-4; ATL105 2026-3, PDF p.514): “046 ECA/ TeleCheck® Service (ECA and Paper Warranty/ Verification) Check”

**ATL105 Reference Compendium v2026-5:**

- **CODE-RULE-003** (compendium p.291): “Financial Prompt Code (El. 78) = 1-char Transaction Type (App. G) + 3-digit Card Type from Financial Prompt table (App. E 2b) → 4 characters total.”
- **compendium p.274**: “071 Fleet One Fleet”
- **compendium p.274**: “060 Voyager℠ Fleet”
- **compendium p.274**: “059 Wright Express Fleet”
- **compendium p.275**: “081 Fuelman/Gascard Fleet”
- **compendium p.274**: “061 Car Care One Proprietary”
- **compendium p.275**: “084 Sinclair® Proprietary”
- **compendium p.274**: “077 Unocal Proprietary”
- **compendium p.274**: “046 ECA/TeleCheck® Service (ECA and Paper Warranty/Verification) Check”

| BR | Card Type sent | Appendix E code of the program | TCs |
|---|---|---|---:|
| Fleet One Fleet | 001 | 071 (Fleet One) | 327 |
| Voyager Fleet | 001 | 060 (Voyager) | 470 |
| Wright Express Fleet | 001 | 059 (Wright Express) | 523 |
| Gascard Fleet | 001 | 081 (Fuelman/Gascard) | 376 |
| Car Care Proprietary | 050 | 061 (Car Care One) | 371 |
| Sinclair Proprietary | 050 | 084 (Sinclair) | 371 |
| Unocal Corporation Proprietary | 050 | 077 (Unocal) | 371 |
| ECA/ TeleCheck Service Check | 041 | 046 (ECA/ TeleCheck Service) | 177 |

**Example:** Car Care Proprietary — [TC-028140](<../full_run Nov 30/car_care_proprietary/test_cases/test_cases.jsonl#L1>), step 1, file [TD-TC-028140.step1.purchase.json](<../full_run Nov 30/car_care_proprietary/test_data/TD-TC-028140.step1.purchase.json>)<br>• Field: `Segment 100 -> PromptCode.CardType`<br>• Actual: `050` → Expected: `061 (Car Care One)`

**Fix:** Send the program's own Appendix E Card Type in every Prompt Code of these BRs.

**BRs (test cases):** Wright Express Fleet (523), Voyager Fleet (470), Gascard Fleet (376), Car Care Proprietary (371), Sinclair Proprietary (371), Unocal Corporation Proprietary (371), Fleet One Fleet (327), ECA/ TeleCheck Service Check (177)

### DF-04 · STAR Signature Debit requests send Card Type 001 (BUYPASS fleet)

**Severity:** High · **Scope:** 1 BR(s), 205 test case(s), 205 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** 205 STAR Signature Debit requests send Card Type 001, the BUYPASS fleet code. Original Signature Debit transactions are processed as credit and need a credit Prompt Code; follow-ups are debit when Settlement Type is S.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.518** (printed Appendix E-1; ATL105 2026-3, PDF p.511): “Original Signature Debit Dual and/or Single Message transactions are always processed as Credit/Signature Debit Dual Message transaction and follow-up Signature Debit transactions are processed as Debit/Signature Debit Single Message transaction when Data Element 198 (Settlement Type) has a value of ‘S’.”
- **ATL105 2026-4, PDF p.521** (printed Appendix E-4; ATL105 2026-3, PDF p.514): “001 BUYPASS fleet Fleet”

**ATL105 Reference Compendium v2026-5:**

- **CODE-RULE-008** (compendium p.291): “Original Signature Debit (dual/single) → processed as Credit/Signature Debit Dual; follow-up processed as Debit/Signature Debit Single when DE 198 Settlement Type = S.”
- **ELEM-A-RULE-085** (compendium p.81): “Signature-debit-eligible transaction → Credit Prompt Code required (not Debit).”

**Example:** STAR Signature Debit Signature Debit — [TC-047880](<../full_run Nov 30/star_signature_debit_signature_debit/test_cases/test_cases.jsonl#L1>), step 1, file [TD-TC-047880.json](<../full_run Nov 30/star_signature_debit_signature_debit/test_data/TD-TC-047880.json>)<br>• Field: `Segment 100 -> PromptCode.CardType`<br>• Actual: `001` → Expected: `020 (original) / 011 (follow-up when Settlement Type = S)`

**Fix:** Use 020 for original Signature Debit transactions and 011 for follow-ups with Settlement Type S.

**BRs (test cases):** STAR Signature Debit Signature Debit (205)

### DF-05 · Totals Request uses the Card Label of another program

**Severity:** Medium · **Scope:** 14 BR(s), 786 test case(s), 786 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** Totals report the transactions under the Card Label of another program. (The validator reports the opposite: it wants CC for every BR.) The PINless BRs' CC label depends on how BUYPASS processed the request and is a point to confirm.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.372** (printed 13-32; ATL105 2026-3, PDF p.365): “MasterCard®/ Visa® CC”
- **ATL105 2026-4, PDF p.373** (printed 13-33; ATL105 2026-3, PDF p.366): “Debit DB Fleet FL Cash CS Proprietary PR Check CK EBT food stamp EF EBT cash EC Stored value activation/deactivation SV1 Stored value purchase/capture /merchandise return SV2 Stored value card replacement SV3 Stored value recharge SV4 ECA/ TeleCheck® service ECA EBT version of WIC EWIC”
- **ATL105 2026-4, PDF p.120** (printed 10-41; ATL105 2026-3, PDF p.118): “Card Label Code: EWIC”

**ATL105 Reference Compendium v2026-5:**

- **ELEM-A-RULE-039** (compendium p.80): “Card Label (13) AN4 left-aligned space-filled; must be one of CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1, SV2, SV3, SV4, ECA, EWIC, EK.”
- **compendium p.60**: “Stored value activation/deactivation SV1 Stored value purchase/capture/merchandise return SV2 Stored value card replacement SV3 Stored value recharge SV4 ECA/TeleCheck® service ECA EBT version of WIC EWIC”
- **SEG-RULE-057** (compendium p.39): “Seg 105 category totals -> max 18 occurrences, sent in specified order CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1, SV2, SV3, SV4, ECA, EWIC, EK.”

| Program | Label sent | Label per ATL105 | TCs |
|---|---|---|---:|
| ECA/ TeleCheck Service Check | CK | ECA | 8 |
| eWIC (3 BRs) | EF | EWIC | 72 |
| Stored value (10 BRs) | CC | SV1-SV4 (by transaction) | 706 |

**Example:** ACS WIC EBT — [TC-047465](<../full_run Nov 30/acs_wic_ebt/test_cases/test_cases.jsonl#L20>), step 2, file [TD-TC-047465.step2.totals.json](<../full_run Nov 30/acs_wic_ebt/test_data/TD-TC-047465.step2.totals.json>)<br>• Field: `Segment 105 -> CardLabel`<br>• Actual: `EF` → Expected: `EWIC`

**Fix:** Use SV1-SV4 for stored value (by transaction), EWIC for eWIC and ECA for ECA/TeleCheck service.

**BRs (test cases):** InComm Stored Value (76), ESI Loyalty (Canada) Stored Value (70), Everywhere Gift Card Stored Value (70), First Data Standard Gift Card Stored Value (70), HRS Stored Value (70), NetSpend Stored Value (70), PayPoint Stored Value (70), Safeway Stored Value (70), Stored Value Systems Stored Value (70), The Home Depot Gift Card Stored Value (70), ACS WIC EBT (24), Kentucky EBT (24), Nevada EBT (24), ECA/ TeleCheck Service Check (8)

### DF-06 · Test expects approval for a transaction ATL105 does not support for the card program

**Severity:** High · **Scope:** 67 BR(s), 393 test case(s), 393 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅ (cancellations only)

**What is wrong:** "(support to confirm) → approved" tests and some flows expect approval for a transaction type that the card program's ATL105 section does not list - for example Mail/Phone and Account Verification on PIN debit, Authorization Only on PINless or EBT, a Time-out Reversal of a debit Completion, anything but a Purchase on a check. ATL105 answers these points, so the expected result is wrong.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.97** (printed 10-18; ATL105 2026-3, PDF p.95): “The following point-of-sale transactions are supported for debit card processing:”
- **ATL105 2026-4, PDF p.97** (printed 10-18; ATL105 2026-3, PDF p.95): “Time-out Reversal for debit Completion transaction is not supported.”
- **ATL105 2026-4, PDF p.106** (printed 10-27; ATL105 2026-3, PDF p.104): “The following point-of-sale transactions are supported for PINless POS Debit card processing: • Purchase • Merchandise Return\Refund • Time-out Reversal (TOR)”
- **ATL105 2026-4, PDF p.108** (printed 10-29; ATL105 2026-3, PDF p.106): “The following point-of-sale transactions are supported for Signature Debit card processing:”
- **ATL105 2026-4, PDF p.114** (printed 10-35; ATL105 2026-3, PDF p.112): “The following transaction types are supported for EBT processing:”
- **ATL105 2026-4, PDF p.117** (printed 10-38; ATL105 2026-3, PDF p.115): “These specifications do not support Return transactions.”
- **ATL105 2026-4, PDF p.128** (printed 10-49; ATL105 2026-3, PDF p.126): “The following point-of-sale transactions are supported for SVC processing:”
- **ATL105 2026-4, PDF p.128** (printed 10-49; ATL105 2026-3, PDF p.126): “The following additional transaction types are supported for InComm: • Account Verification (Preauthorization Activation)”
- **ATL105 2026-4, PDF p.132** (printed 10-53; ATL105 2026-3, PDF p.130): “The following transaction is supported for check processing: • Purchase”
- **ATL105 2026-4, PDF p.135** (printed 10-56; ATL105 2026-3, PDF p.133): “The following point-of-sale transactions can include loyalty card information: • Purchase/Capture • Purchase Reversal • Time-out Reversal (TOR)”
- **ATL105 2026-4, PDF p.546** (printed Appendix G-2; ATL105 2026-3, PDF p.539): “S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction.”

**ATL105 Reference Compendium v2026-5:**

- **compendium p.277**: “S Cancellation Cancels a stored value card, credit Authorization Only, and debit Authorization Only transaction”

**Compendium:** the per-program support lists are in ATL105 Chapter 10, which the compendium does not cover; it confirms the 19 cancellations on EBT, check and loyalty cards through Appendix G (quoted above).

| Program | Transaction expected to be approved | TCs | ATL105 section | Compendium |
|---|---|---:|---|---|
| Check | account verification | 5 | 10.8.2 (PDF p.132) | not covered |
| Check | auth only | 5 | 10.8.2 (PDF p.132) | not covered |
| Check | cancellation | 5 | 10.8.2 (PDF p.132) | App. G (p.277) |
| Check | moto auth only | 5 | 10.8.2 (PDF p.132) | not covered |
| Check | moto purchase | 5 | 10.8.2 (PDF p.132) | not covered |
| Check | return | 5 | 10.8.2 (PDF p.132) | not covered |
| Check | reversal | 5 | 10.8.2 (PDF p.132) | not covered |
| Check | timeout reversal | 5 | 10.8.2 (PDF p.132) | not covered |
| Debit (PIN) | account verification | 17 | 10.2.2 (PDF p.97) | not covered |
| Debit (PIN) | moto auth only | 17 | 10.2.2 (PDF p.97) | not covered |
| Debit (PIN) | moto purchase | 17 | 10.2.2 (PDF p.97) | not covered |
| Debit (PIN) | timeout reversal of a debit completion | 82 | 10.2.2 (PDF p.97) | not covered |
| EBT | account verification | 13 | 10.5.3 (PDF p.114) | not covered |
| EBT | auth only | 13 | 10.5.3 (PDF p.114) | not covered |
| EBT | cancellation | 13 | 10.5.3 (PDF p.114) | App. G (p.277) |
| EBT | moto auth only | 13 | 10.5.3 (PDF p.114) | not covered |
| EBT | moto purchase | 13 | 10.5.3 (PDF p.114) | not covered |
| eWIC | account verification | 3 | 10.5.5.1-10.5.5.2 (PDF p.117-120) | not covered |
| eWIC | moto auth only | 3 | 10.5.5.1-10.5.5.2 (PDF p.117-120) | not covered |
| eWIC | moto purchase | 3 | 10.5.5.1-10.5.5.2 (PDF p.117-120) | not covered |
| eWIC | return | 3 | 10.5.5.1-10.5.5.2 (PDF p.117-120) | not covered |
| eWIC | timeout reversal | 3 | 10.5.5.1-10.5.5.2 (PDF p.117-120) | not covered |
| Loyalty | account verification | 1 | 10.9.2 (PDF p.135) | not covered |
| Loyalty | auth only | 1 | 10.9.2 (PDF p.135) | not covered |
| Loyalty | cancellation | 1 | 10.9.2 (PDF p.135) | App. G (p.277) |
| Loyalty | moto auth only | 1 | 10.9.2 (PDF p.135) | not covered |
| Loyalty | moto purchase | 1 | 10.9.2 (PDF p.135) | not covered |
| Loyalty | return | 1 | 10.9.2 (PDF p.135) | not covered |
| PINless POS Debit | account verification | 17 | 10.3.2 (PDF p.106) | not covered |
| PINless POS Debit | auth only | 17 | 10.3.2 (PDF p.106) | not covered |
| PINless POS Debit | cancellation | 17 | 10.3.2 (PDF p.106) | not covered |
| PINless POS Debit | moto auth only | 17 | 10.3.2 (PDF p.106) | not covered |
| PINless POS Debit | moto purchase | 17 | 10.3.2 (PDF p.106) | not covered |
| PINless POS Debit | reversal | 17 | 10.3.2 (PDF p.106) | not covered |
| STAR Signature Debit | account verification | 1 | 10.4.2 (PDF p.108) | not covered |
| STAR Signature Debit | moto auth only | 1 | 10.4.2 (PDF p.108) | not covered |
| STAR Signature Debit | moto purchase | 1 | 10.4.2 (PDF p.108) | not covered |
| Stored value | account verification | 9 | 10.7.3 (PDF p.128) | not covered |
| Stored value | moto auth only | 10 | 10.7.3 (PDF p.128) | not covered |
| Stored value | moto purchase | 10 | 10.7.3 (PDF p.128) | not covered |

**Example:** A Toda Hora Banco Popular Debit — [TC-027199](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl#L86>), step 3, file [TD-TC-027199.step3.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_data/TD-TC-027199.step3.timeout-reversal.json>)<br>• Field: `timeout_reversal of a debit completion`<br>• Actual: `expected approved` → Expected: `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion transaction is not supported)`

**Fix:** Expect a decline ("not supported") or remove the test. For the debit flows, replace the Time-out Reversal of the Completion by the resend of the Completion that Section 10.2.1.2 describes.

**BRs (test cases):** Accel Debit (9), Interlink Debit (9), Maestro Direct Debit (9), NYCE Debit (9), PULSE Debit (9), Shazam Debit (9), STAR Debit (9), BUYCheck Check (8), Certegy Check (8), ECA/ TeleCheck Service Check (8), LML Check Service Check (8), PayPoint Check (8), A Toda Hora Banco Popular Debit (7), A Toda Hora Global Debit (7), Bank of America Direct Debit (7), Bank of America PayPoint Debit (7), ConnectPay Debit (7), Credit Union 24-FID Debit (7), Jeanie Direct Debit (7), Optis (Omaha) Cycle Debit (7), Wells Fargo Direct Debit (7), Wells Fargo PayPoint Debit (7), A Toda Hora Banco Popular PINless POS Debit (6), A Toda Hora Global PINless POS Debit (6), Accel PINless POS Debit (6), Bank of America Direct PINless POS Debit (6), Bank of America PayPoint PINless POS Debit (6), ConnectPay PINless POS Debit (6), Credit Union 24-FID PINless POS Debit (6), First Data Loyalty solutions Loyalty (6), Interlink PINless POS Debit (6), Jeanie Direct PINless POS Debit (6), Maestro Direct PINless POS Debit (6), NYCE PINless POS Debit (6), Optis (Omaha) Cycle PINless POS Debit (6), PULSE PINless POS Debit (6), Shazam PINless POS Debit (6), STAR PINless POS Debit (6), Wells Fargo Direct PINless POS Debit (6), Wells Fargo PayPoint PINless POS Debit (6), A Toda Hora Banco Popular EBT (5), A Toda Hora Global EBT (5), ACS Direct EBT (5), ACS WIC EBT (5), Bank of America/Deluxe EBT (5), Deluxe EBT (5), EDS EBT (5), Kentucky EBT (5), Lockheed Martin INS EBT (5), Nevada EBT (5), Northeast Coalition of States EBT (5), Southern Alliance of States EBT (5), Transactive EBT (Illinois) EBT (5), Transactive EBT (Texas) EBT (5), Walmart MDEX EBT (5), Western States EBT Association EBT (5), ESI Loyalty (Canada) Stored Value (3), Everywhere Gift Card Stored Value (3), First Data Standard Gift Card Stored Value (3), HRS Stored Value (3), NetSpend Stored Value (3), PayPoint Stored Value (3), Safeway Stored Value (3), STAR Signature Debit Signature Debit (3), Stored Value Systems Stored Value (3), The Home Depot Gift Card Stored Value (3), InComm Stored Value (2)

### DF-07 · Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit

**Severity:** High · **Scope:** 74 BR(s), 3,194 test case(s), 5,060 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** Credential on File tests (Table 005 = 101, Table 032/08 = C) exist for PINless debit, EBT, eWIC, stored value, check, fleet and proprietary BRs. Entry mode 10 is defined only for Visa, MasterCard, Discover and Amex credit (and the debit follow-ons of a credit COF original). The validator reports these steps as "Table 056/09 missing" or "Table 030 missing", which is the wrong reason. MasterCard Fleet (card type 080) is not counted here: ATL105 10.1.8 lists it among the electronic credit cards, so its Credential on File tests are a point to confirm (section 6).

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.638** (printed Appendix J-1; ATL105 2026-3, PDF p.631): “Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions where merchant or cardholder is initiating a transaction based on the credentials already stored on the file.”

**ATL105 Reference Compendium v2026-5:**

- **CODE-RULE-024** (compendium p.291): “PAN entry mode 10 (COF) → only for subsequent stored-credential Visa/MC/Discover/Amex credit (and subsequent Debit Completions/Reversals of credit COF); never on the first credential- storing transaction.”
- **VARINFO-RULE-057** (compendium p.258): “Subsequent COF (Visa/MC/Discover/Amex, CIT or MIT) → 032/08 = C”

| Program | Requests | TCs |
|---|---:|---:|
| Check | 76 | 76 |
| EBT | 754 | 481 |
| eWIC | 165 | 108 |
| Fleet | 1,007 | 615 |
| PINless POS Debit | 649 | 462 |
| Proprietary | 1,508 | 871 |
| Stored value | 901 | 581 |

**Example:** A Toda Hora Banco Popular EBT — [TC-027932](<../full_run Nov 30/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl#L187>), step 1, file [TD-TC-027932.json](<../full_run Nov 30/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027932.json>)<br>• Field: `Segment 111 -> Table 005 (POS Entry Mode)`<br>• Actual: `101` → Expected: `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (Appendix J note 2)`

**Fix:** Remove the subsequent Credential on File scenarios from these BRs. (Initial set-ups, Table 032/08 = I, are a separate point to confirm; Accel/STAR debit COF too.)

**BRs (test cases):** Alliance Data Systems Proprietary (67), Car Care Proprietary (67), Citi Proprietary (67), Comdata Corporation Proprietary (67), ECA/TeleCheck Debit Proprietary (67), HSBC Direct Proprietary (67), HSBC PayPoint Proprietary (67), Optum Proprietary (67), Sinclair Proprietary (67), Sun Oil Proprietary (67), Texaco Proprietary (67), Unocal Corporation Proprietary (67), Valero Proprietary (67), InComm Stored Value (59), ESI Loyalty (Canada) Stored Value (58), Everywhere Gift Card Stored Value (58), First Data Standard Gift Card Stored Value (58), HRS Stored Value (58), NetSpend Stored Value (58), PayPoint Stored Value (58), Safeway Stored Value (58), Stored Value Systems Stored Value (58), The Home Depot Gift Card Stored Value (58), COMDATA Fleet Fleet (51), Acormida (BP PayPoint) Fleet (49), BUYPASS Fleet (49), Cardlock (BP PayPoint) Fleet (49), Fleetcor2 Fleet (49), Gascard Fleet (49), Valero Fleet (49), WEX ISO Fleet (49), Wright Express Fleet (49), Voyager Fleet (44), WEX OTR Fleet Fleet (44), Fleet One Fleet (42), FleetCor Fleet (42), A Toda Hora Banco Popular EBT (37), A Toda Hora Global EBT (37), ACS Direct EBT (37), Bank of America/Deluxe EBT (37), Deluxe EBT (37), EDS EBT (37), Lockheed Martin INS EBT (37), Northeast Coalition of States EBT (37), Southern Alliance of States EBT (37), Transactive EBT (Illinois) EBT (37), Transactive EBT (Texas) EBT (37), Walmart MDEX EBT (37), Western States EBT Association EBT (37), ACS WIC EBT (36), Kentucky EBT (36), Nevada EBT (36), NYCE PINless POS Debit (28), PULSE PINless POS Debit (28), STAR PINless POS Debit (28), A Toda Hora Banco Popular PINless POS Debit (27), A Toda Hora Global PINless POS Debit (27), Accel PINless POS Debit (27), Bank of America Direct PINless POS Debit (27), Bank of America PayPoint PINless POS Debit (27), ConnectPay PINless POS Debit (27), Credit Union 24-FID PINless POS Debit (27), Interlink PINless POS Debit (27), Jeanie Direct PINless POS Debit (27), Maestro Direct PINless POS Debit (27), Optis (Omaha) Cycle PINless POS Debit (27), Shazam PINless POS Debit (27), Wells Fargo Direct PINless POS Debit (27), Wells Fargo PayPoint PINless POS Debit (27), ECA/ TeleCheck Service Check (16), BUYCheck Check (15), Certegy Check (15), LML Check Service Check (15), PayPoint Check (15)

### DF-08 · PINless debit tests key the card (entry mode 01 / 79)

**Severity:** High · **Scope:** 17 BR(s), 1,056 test case(s), 1,430 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ➖ (not covered)

**What is wrong:** PINless debit tests send keyed entries (011) and chip fallback to manual (791). A PINless card must be swiped, dipped or tapped, and debit cards cannot be keyed. The follow-on expiry findings on these tests (DF-10) are a consequence.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.106** (printed 10-27; ATL105 2026-3, PDF p.104): “For MSR, Card must be swiped at a POS device”
- **ATL105 2026-4, PDF p.96** (printed 10-17; ATL105 2026-3, PDF p.94): “Manual entry is not allowed on a debit card transaction.”

**Compendium:** NOT IN COMPENDIUM - card entry requirements per program are in ATL105 Chapter 10.

**Example:** A Toda Hora Banco Popular PINless POS Debit — [TC-027542](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl#L121>), step 1, file [TD-TC-027542.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027542.json>)<br>• Field: `Segment 111 -> Table 005 (POS Entry Mode)`<br>• Actual: `011` → Expected: `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual entry on debit - 10.2.1.4`

**Fix:** Remove the Manual/Keyed and Chip Fallback to manual scenarios from the PINless BRs.

**BRs (test cases):** Maestro Direct PINless POS Debit (64), A Toda Hora Banco Popular PINless POS Debit (62), A Toda Hora Global PINless POS Debit (62), Accel PINless POS Debit (62), Bank of America Direct PINless POS Debit (62), Bank of America PayPoint PINless POS Debit (62), ConnectPay PINless POS Debit (62), Credit Union 24-FID PINless POS Debit (62), Interlink PINless POS Debit (62), Jeanie Direct PINless POS Debit (62), NYCE PINless POS Debit (62), Optis (Omaha) Cycle PINless POS Debit (62), PULSE PINless POS Debit (62), Shazam PINless POS Debit (62), STAR PINless POS Debit (62), Wells Fargo Direct PINless POS Debit (62), Wells Fargo PayPoint PINless POS Debit (62)

### DF-09 · Totals Request does not match the approved transactions of the flow

**Severity:** High · **Scope:** 64 BR(s), 604 test case(s), 604 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** (1) Authorization Only → Completion → Totals reports amount 00000000 and Grand Total 00000000 - the Completion (Transaction Type 0) is a Purchase/Capture and adds its amount; (2) stored value and loyalty Purchase → Totals report amount 00000000 after a $15.00 purchase; (3) stored value and loyalty Purchase → Purchase Reversal → Totals still report count 00001 although the reversal subtracts the transaction and a bucket without data is not sent.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.72** (printed 9-8; ATL105 2026-3, PDF p.70): “A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total.”
- **ATL105 2026-4, PDF p.72** (printed 9-8; ATL105 2026-3, PDF p.70): “A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total.”
- **ATL105 2026-4, PDF p.545** (printed Appendix G-1; ATL105 2026-3, PDF p.538): “0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion”
- **ATL105 2026-4, PDF p.128** (printed 10-49; ATL105 2026-3, PDF p.126): “The POS device must subtract this amount from the SVC bucket and subtract this transaction from the SVC quantity.”

**ATL105 Reference Compendium v2026-5:**

- **CODE-RULE-052** (compendium p.292): “Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only.”
- **CODE-RULE-053** (compendium p.292): “Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO.”
- **SEG-RULE-058** (compendium p.39): “Seg 105 card type with no data -> its category total is not sent (sent only when data occurs).”
- **ELEM-A-RULE-041** (compendium p.80): “Card Type Total Amount (15) N8 00000000–99999999; Card Type Total Count (16) N5 00001–99999.”

| Flow | TCs | Actual | Expected |
|---|---:|---|---|
| Authorization Only (or Mail/Phone AO) → Completion → Totals | 434 | count 00001, amount 00000000, grand total 00000000 | count 00001, amount 00001500, grand total 00001500 |
| Stored value / loyalty Purchase → Totals | 82 | count 00001, amount 00000000, grand total 00000000 | count 00001, amount 00001500, grand total 00001500 |
| Stored value / loyalty Purchase → Purchase Reversal → Totals | 88 | count 00001, amount 00000000 | bucket not sent (count 0) |

**Example:** A Toda Hora Banco Popular Debit — [TC-027204](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl#L91>), step 3, file [TD-TC-027204.step3.totals.json](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_data/TD-TC-027204.step3.totals.json>)<br>• Field: `TD-TC-027204.step3.totals.json -> Totals Data Segment`<br>• Actual: `count 00001, amount 00000000, grand total 00000000` → Expected: `Count 00001, amount 00001500, grand total 00001500`

**Fix:** Compute the totals from the approved steps: completion and purchase amounts in the card bucket and the grand total; no remaining count after a reversal.

**BRs (test cases):** ESI Loyalty (Canada) Stored Value (24), Everywhere Gift Card Stored Value (24), First Data Standard Gift Card Stored Value (24), HRS Stored Value (24), InComm Stored Value (24), NetSpend Stored Value (24), PayPoint Stored Value (24), Safeway Stored Value (24), Stored Value Systems Stored Value (24), The Home Depot Gift Card Stored Value (24), American Express Credit (10), Discover Network Credit (10), First Data Loyalty solutions Loyalty (10), MasterCard Credit (10), Visa Credit (10), ACS WIC EBT (8), Alliance Data Systems Proprietary (8), Car Care Proprietary (8), Citi Proprietary (8), Comdata Corporation Proprietary (8), ECA/TeleCheck Debit Proprietary (8), HSBC Direct Proprietary (8), HSBC PayPoint Proprietary (8), Kentucky EBT (8), MasterCard Fleet (8), Nevada EBT (8), Optum Proprietary (8), Sinclair Proprietary (8), STAR Signature Debit Signature Debit (8), Sun Oil Proprietary (8), Texaco Proprietary (8), Unocal Corporation Proprietary (8), Valero Proprietary (8), Voyager Fleet (8), Wright Express Fleet (8), Accel Debit (6), Acormida (BP PayPoint) Fleet (6), BUYPASS Fleet (6), Cardlock (BP PayPoint) Fleet (6), COMDATA Fleet Fleet (6), Fleet One Fleet (6), Fleetcor2 Fleet (6), FleetCor Fleet (6), Gascard Fleet (6), Interlink Debit (6), Maestro Direct Debit (6), Moneris (Canada) Credit (6), NYCE Debit (6), PULSE Debit (6), Shazam Debit (6), STAR Debit (6), Valero Fleet (6), WEX ISO Fleet (6), WEX OTR Fleet Fleet (6), A Toda Hora Banco Popular Debit (4), A Toda Hora Global Debit (4), Bank of America Direct Debit (4), Bank of America PayPoint Debit (4), ConnectPay Debit (4), Credit Union 24-FID Debit (4), Jeanie Direct Debit (4), Optis (Omaha) Cycle Debit (4), Wells Fargo Direct Debit (4), Wells Fargo PayPoint Debit (4)

### DF-10 · Follow-on step repeats the keyed MMYY expiry instead of YYMM

**Severity:** Medium · **Scope:** 30 BR(s), 2,080 test case(s), 2,720 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ➖ (not covered)

**What is wrong:** After a keyed original (expiry MMYY, e.g. 0332) the follow-on step (reversal, time-out reversal, completion, cancellation) repeats the MMYY value. Follow-ons are built from stored card data: Account Number = YYMM. Confirmed for credit (incl. MasterCard Fleet), PINless and Signature debit and stored value, where ATL105 states the YYMM rule; EBT, other fleet and proprietary programs are a point to confirm.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.372** (printed 13-32; ATL105 2026-3, PDF p.365): “For a card whose number has been manually entered, the expiration date is in MMYY format”
- **ATL105 2026-4, PDF p.94** (printed 10-15; ATL105 2026-3, PDF p.92): “The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM).”
- **ATL105 2026-4, PDF p.94** (printed 10-15; ATL105 2026-3, PDF p.92): “all electronic credit (American Express®, Diners Club®, Discover® Network, JCB®, MasterCard®, MasterCard® Fleet, Visa®, and Visa® Fleet) transactions”
- **ATL105 2026-4, PDF p.105** (printed 10-26; ATL105 2026-3, PDF p.103): “The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM).”
- **ATL105 2026-4, PDF p.131** (printed 10-52; ATL105 2026-3, PDF p.129): “Partial Track 2 Data consists of the Primary Account Number, followed by “=” sign—rather than a field separator—followed by the 4-digit expiration date (Storage format: YYMM).”

**ATL105 Reference Compendium v2026-5:**

- **ELEM-A-RULE-036** (compendium p.80): “Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards.”

**Compendium:** the compendium only states MMYY for a manually keyed card (quoted above); the YYMM rule for follow-ons is in ATL105 Chapter 10, which it does not cover.

**Example:** A Toda Hora Banco Popular PINless POS Debit — [TC-027426](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl#L13>), step 2, file [TD-TC-027426.step2.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027426.step2.timeout-reversal.json>)<br>• Field: `TD-TC-027426.step2.timeout-reversal.json -> Standard Message Data Segment -> CardDiscretionaryBlockData`<br>• Actual: `0230` → Expected: `A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0230 -> 3002).`

**Fix:** Swap month and year in every follow-on step (0332 → 3203).

**BRs (test cases):** Moneris (Canada) Credit (196), STAR Signature Debit Signature Debit (161), A Toda Hora Banco Popular PINless POS Debit (64), A Toda Hora Global PINless POS Debit (64), Accel PINless POS Debit (64), Bank of America Direct PINless POS Debit (64), Bank of America PayPoint PINless POS Debit (64), ConnectPay PINless POS Debit (64), Credit Union 24-FID PINless POS Debit (64), Interlink PINless POS Debit (64), Jeanie Direct PINless POS Debit (64), Maestro Direct PINless POS Debit (64), NYCE PINless POS Debit (64), Optis (Omaha) Cycle PINless POS Debit (64), PULSE PINless POS Debit (64), Shazam PINless POS Debit (64), STAR PINless POS Debit (64), Wells Fargo Direct PINless POS Debit (64), Wells Fargo PayPoint PINless POS Debit (64), ESI Loyalty (Canada) Stored Value (59), Everywhere Gift Card Stored Value (59), First Data Standard Gift Card Stored Value (59), HRS Stored Value (59), InComm Stored Value (59), NetSpend Stored Value (59), PayPoint Stored Value (59), Safeway Stored Value (59), Stored Value Systems Stored Value (59), The Home Depot Gift Card Stored Value (59), MasterCard Fleet (45)

### DF-11 · Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry

**Severity:** Medium · **Scope:** 25 BR(s), 1,381 test case(s), 1,390 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** The step reads the card (stripe 90/91, chip 05/07, mobile 82) but Card Discretionary Block Data holds only a 4-digit expiry - the track data after the '=' (expiry YYMM + service code + discretionary data) is missing.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.371** (printed 13-31; ATL105 2026-3, PDF p.364): “If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel.”

**ATL105 Reference Compendium v2026-5:**

- **ELEM-A-RULE-010** (compendium p.79): “Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator.”
- **ELEM-A-RULE-036** (compendium p.80): “Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards.”

**Example:** A Toda Hora Banco Popular PINless POS Debit — [TC-027426](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl#L13>), step 1, file [TD-TC-027426.step1.purchase.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027426.step1.purchase.json>)<br>• Field: `TD-TC-027426.step1.purchase.json -> Standard Message Data Segment -> CardDiscretionaryBlockData`<br>• Actual: `0230` → Expected: `A value that meets: AN, variable length 51.`

**Fix:** Send the card's Track 2 (equivalent) data after the '=', or use a keyed entry mode where the card is keyed.

**BRs (test cases):** Moneris (Canada) Credit (262), STAR Signature Debit Signature Debit (148), A Toda Hora Banco Popular PINless POS Debit (55), A Toda Hora Global PINless POS Debit (55), Accel PINless POS Debit (55), Bank of America Direct PINless POS Debit (55), Bank of America PayPoint PINless POS Debit (55), ConnectPay PINless POS Debit (55), Credit Union 24-FID PINless POS Debit (55), Interlink PINless POS Debit (55), Jeanie Direct PINless POS Debit (55), Maestro Direct PINless POS Debit (55), NYCE PINless POS Debit (55), Optis (Omaha) Cycle PINless POS Debit (55), PULSE PINless POS Debit (55), Shazam PINless POS Debit (55), STAR PINless POS Debit (55), Wells Fargo Direct PINless POS Debit (55), Wells Fargo PayPoint PINless POS Debit (55), Shared part: Data Element Validation (16), Discover Network Credit (7), American Express Credit (5), MasterCard Credit (4), MasterCard Fleet (2), Visa Credit (2)

### DF-12 · Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken)

**Severity:** Medium · **Scope:** 39 BR(s), 59 test case(s), 59 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** Negative tests that should change one field (e.g. "Partial Approval Indicator one byte over", "Product Code sent empty") also send Table 005 = 021 on a new magnetic-stripe request. Entry mode 02 is the follow-on value of a 90 original, so the request breaks a second rule and a decline cannot be attributed to the field under test.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.638** (printed Appendix J-1; ATL105 2026-3, PDF p.631): “02 Magnetic stripe read with partial track data1 sent to the host”
- **ATL105 2026-4, PDF p.638** (printed Appendix J-1; ATL105 2026-3, PDF p.631): “They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used.”

**ATL105 Reference Compendium v2026-5:**

- **CODE-RULE-023** (compendium p.291): “Void/Completion of an original with PAN entry mode 90 → send 02; otherwise reuse original PAN entry mode.”
- **CODE-RULE-022** (compendium p.291): “POS Entry Mode (El. 113) = 2-digit PAN entry mode + 1-digit PIN capability; must persist across transaction lifecycle.”

**Example:** A Toda Hora Banco Popular Debit — [TC-027408](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl#L250>), step 1, file [TD-TC-027408.json](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_data/TD-TC-027408.json>)<br>• Field: `TD-TC-027408.json -> Variable Information Data Segment -> VariableInformationSection[0]`<br>• Actual: `021` → Expected: `901 (Table 005 of the approved test; 02 is only for a follow-on of a 90 original)`

**Fix:** Keep Table 005 = 901 (as in the approved test) and change only the field under test.

**BRs (test cases):** Shared part: Data Element Validation (8), Moneris (Canada) Credit (5), Acormida (BP PayPoint) Fleet (2), BUYPASS Fleet (2), Cardlock (BP PayPoint) Fleet (2), COMDATA Fleet Fleet (2), Fleetcor2 Fleet (2), Gascard Fleet (2), Valero Fleet (2), WEX ISO Fleet (2), WEX OTR Fleet Fleet (2), A Toda Hora Banco Popular Debit (1), A Toda Hora Global Debit (1), Alliance Data Systems Proprietary (1), Bank of America Direct Debit (1), Bank of America PayPoint Debit (1), Car Care Proprietary (1), Citi Proprietary (1), Comdata Corporation Proprietary (1), ConnectPay Debit (1), Credit Union 24-FID Debit (1), ECA/TeleCheck Debit Proprietary (1), Fleet One Fleet (1), FleetCor Fleet (1), HSBC Direct Proprietary (1), HSBC PayPoint Proprietary (1), Jeanie Direct Debit (1), MasterCard Credit (1), MasterCard Fleet (1), Optis (Omaha) Cycle Debit (1), Optum Proprietary (1), Sinclair Proprietary (1), Sun Oil Proprietary (1), Texaco Proprietary (1), Unocal Corporation Proprietary (1), Valero Proprietary (1), Visa Credit (1), Wells Fargo Direct Debit (1), Wells Fargo PayPoint Debit (1)

### DF-13 · Approved Purchase / Authorization Only step accepts several Response Codes

**Severity:** Low · **Scope:** 4 BR(s), 39 test case(s), test case level · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** Approved Purchase/Capture or Authorization Only steps accept several Response Codes (e.g. any of 0, 1, 2) instead of the one Element 83 gives for that transaction.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.404** (printed 13-64; ATL105 2026-3, PDF p.397): “0 Approved—Purchase/Capture”
- **ATL105 2026-4, PDF p.404** (printed 13-64; ATL105 2026-3, PDF p.397): “2 Approved—Authorization only”

**ATL105 Reference Compendium v2026-5:**

- **compendium p.70**: “0 Approved—Purchase/Capture”
- **compendium p.70**: “2 Approved—Authorization only”
- **ELEM-A-RULE-090** (compendium p.81): “Response Code (83) AN1 must be one of 0–9, B, C, D, E, F, G, H, J, K, L, M, N, O, P , S, T, U, V, W, X, Y with context-specific meaning (1, L, M, X overloaded).”

**Example:** American Express Credit — [TC-012147](<../full_run Nov 30/american_express_credit/test_cases/test_cases.jsonl#L495>)<br>• Field: `test case expected_response.response_code (step 1)`<br>• Actual: `any of 0, 1, 2` → Expected: `State the one expected Response Code for this transaction type (from BUYPASS or a reference run).`

**Fix:** Expect 0 for Purchase/Capture and Completion steps and 2 for Authorization Only steps.

**BRs (test cases):** Visa Credit (13), Discover Network Credit (10), MasterCard Credit (9), American Express Credit (7)

### DF-14 · ATL105 citations in the test cases are not word for word, on the wrong page or from another context

**Severity:** Low · **Scope:** 101 BR(s), 4,569 test case(s), test case level · **Confirmed by:** ATL105 spec ✅ · Compendium ➖ (not covered)

**What is wrong:** The test cases quote ATL105 text that is not word for word on the cited page (Q-03), is on another page (Q-02), is not in ATL105 (Q-01) or comes from an unrelated section (Q-04).

**ATL105 basis:** the validator compares each test case's quotes with the text of the ATL105 PDF page they cite; no further rule is needed.

**Compendium:** not applicable (a citation check).

**Example:** A Toda Hora Banco Popular Debit — [TC-027176](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl#L68>)<br>• Field: `test case spec_basis`<br>• Actual: `stored credential POS Entry Mode value of '10'` → Expected: `Quote the text exactly as it appears on the page.`

**Fix:** Copy the ATL105 sentence word for word and cite the page it is on.

**BRs (test cases):** Shared part: Data Element Validation (756), Voyager Fleet (472), Discover Network Credit (100), MasterCard Credit (95), Visa Credit (94), American Express Credit (88), MasterCard Fleet (55), Moneris (Canada) Credit (55), Wright Express Fleet (51), BUYPASS Fleet (40), Valero Fleet (40), WEX ISO Fleet (40), Accel Debit (37), ESI Loyalty (Canada) Stored Value (37), Everywhere Gift Card Stored Value (37), First Data Standard Gift Card Stored Value (37), HRS Stored Value (37), InComm Stored Value (37), NetSpend Stored Value (37), PayPoint Stored Value (37), Safeway Stored Value (37), STAR Debit (37), Stored Value Systems Stored Value (37), The Home Depot Gift Card Stored Value (37), ACS WIC EBT (36), BUYCheck Check (36), Certegy Check (36), Fleet One Fleet (36), FleetCor Fleet (36), Kentucky EBT (36), LML Check Service Check (36), Nevada EBT (36), PayPoint Check (36), Acormida (BP PayPoint) Fleet (35), Cardlock (BP PayPoint) Fleet (35), Fleetcor2 Fleet (35), Gascard Fleet (35), WEX OTR Fleet Fleet (35), A Toda Hora Banco Popular EBT (34), A Toda Hora Global EBT (34), ACS Direct EBT (34), Bank of America/Deluxe EBT (34), Deluxe EBT (34), EDS EBT (34), Lockheed Martin INS EBT (34), Maestro Direct Debit (34), Maestro Direct PINless POS Debit (34), Northeast Coalition of States EBT (34), Southern Alliance of States EBT (34), Transactive EBT (Illinois) EBT (34), Transactive EBT (Texas) EBT (34), Walmart MDEX EBT (34), Western States EBT Association EBT (34), Interlink Debit (33), A Toda Hora Banco Popular PINless POS Debit (32), A Toda Hora Global PINless POS Debit (32), Accel PINless POS Debit (32), Bank of America Direct PINless POS Debit (32), Bank of America PayPoint PINless POS Debit (32), COMDATA Fleet Fleet (32), ConnectPay PINless POS Debit (32), Credit Union 24-FID PINless POS Debit (32), Interlink PINless POS Debit (32), Jeanie Direct PINless POS Debit (32), NYCE Debit (32), NYCE PINless POS Debit (32), Optis (Omaha) Cycle PINless POS Debit (32), PULSE Debit (32), PULSE PINless POS Debit (32), Shazam Debit (32), Shazam PINless POS Debit (32), STAR PINless POS Debit (32), Wells Fargo Direct PINless POS Debit (32), Wells Fargo PayPoint PINless POS Debit (32), ECA/ TeleCheck Service Check (31), STAR Signature Debit Signature Debit (31), First Data Loyalty solutions Loyalty (28), Alliance Data Systems Proprietary (22), Car Care Proprietary (22), Citi Proprietary (22), Comdata Corporation Proprietary (22), ECA/TeleCheck Debit Proprietary (22), HSBC Direct Proprietary (22), HSBC PayPoint Proprietary (22), Optum Proprietary (22), Sinclair Proprietary (22), Sun Oil Proprietary (22), Texaco Proprietary (22), Unocal Corporation Proprietary (22), Valero Proprietary (22), A Toda Hora Banco Popular Debit (17), A Toda Hora Global Debit (17), Bank of America Direct Debit (17), Bank of America PayPoint Debit (17), ConnectPay Debit (17), Credit Union 24-FID Debit (17), Jeanie Direct Debit (17), Optis (Omaha) Cycle Debit (17), Wells Fargo Direct Debit (17), Wells Fargo PayPoint Debit (17), Shared part: Terminal & Host Operations (11)

### DF-15 · Reversal / cancellation sent without the original's Approval Number

**Severity:** Medium · **Scope:** 26 BR(s), 77 test case(s), 77 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** Standalone reversal / cancellation tests send an empty Approval Number. Reversals are matched to their original by the Approval Number, which a standalone test does not have.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.368** (printed 13-28; ATL105 2026-3, PDF p.361): “Required on reversals for matching information to the original purchase.”

**ATL105 Reference Compendium v2026-5:**

- **ELEM-A-RULE-025** (compendium p.79): “Approval Number (5): AN 6 fixed, space-filled; required on reversals.”
- **compendium p.58**: “Required on reversals for matching to the original purchase.”

**Example:** Acormida (BP PayPoint) Fleet — [TC-024219](<../full_run Nov 30/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34>), step 1, file [TD-TC-024219.json](<../full_run Nov 30/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json>)<br>• Field: `TD-TC-024219.json -> Standard Message Data Segment -> ApprovalNumber`<br>• Actual: `(empty)` → Expected: `Populate Approval Number.`

**Fix:** Build these tests as flows (original → reversal / cancellation carrying the original's Approval Number).

**BRs (test cases):** MasterCard Fleet (4), Acormida (BP PayPoint) Fleet (3), Alliance Data Systems Proprietary (3), BUYPASS Fleet (3), Car Care Proprietary (3), Cardlock (BP PayPoint) Fleet (3), Citi Proprietary (3), Comdata Corporation Proprietary (3), ECA/TeleCheck Debit Proprietary (3), Fleet One Fleet (3), Fleetcor2 Fleet (3), FleetCor Fleet (3), Gascard Fleet (3), HSBC Direct Proprietary (3), HSBC PayPoint Proprietary (3), Optum Proprietary (3), Sinclair Proprietary (3), Sun Oil Proprietary (3), Texaco Proprietary (3), Unocal Corporation Proprietary (3), Valero Fleet (3), Valero Proprietary (3), WEX ISO Fleet (3), WEX OTR Fleet Fleet (3), Wright Express Fleet (3), Voyager Fleet (1)

### DF-16 · Test data does not meet the test case's own rule check

**Severity:** Low · **Scope:** 3 BR(s), 121 test case(s), 170 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ➖ (not covered)

**What is wrong:** The test data contradicts a rule check written in its own test case (e.g. loyalty tests assert a Table 005 entry mode that the Loyalty request does not send; Moneris split tender asserts a second card but repeats the first).

**ATL105 basis:** the test case's own rule_checks - a test-artifact check.

**Compendium:** not applicable (a test-artifact check).

**Example:** Shared part: Data Element Validation — [TC-052759](<../full_run Nov 30/data_element_validation/test_cases/test_cases.jsonl#L847>), step 1, file [TD-TC-052759.json](<../full_run Nov 30/data_element_validation/test_data/TD-TC-052759.json>)<br>• Field: `test case rule_checks DIM-ENTRY-MODE (step 1)`<br>• Actual: `Table 005 is not sent` → Expected: `Correct the test data (or the rule check) so that the assertion holds.`

**Fix:** Correct the test data or the rule check so that the test case's own assertion holds.

**BRs (test cases):** First Data Loyalty solutions Loyalty (106), Moneris (Canada) Credit (13), Shared part: Data Element Validation (2)

### DF-17 · EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule

**Severity:** Medium · **Scope:** 13 BR(s), 13 test case(s), test case level · **Confirmed by:** ATL105 spec ✅ · Compendium ➖ (not covered)

**What is wrong:** EBT negative tests expect a decline because the EBT Data Segment (103) is left out of a purchase. Segment 103 is conditional - sent only when the transaction needs EBT data - so its absence is not a reason to decline.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.168** (printed 11-5; ATL105 2026-3, PDF p.165): “103 EBT Data Segment 3,334 C Contains EBT-specific data. Sent only on transactions requiring EBT data.”

**Compendium:** NOT IN COMPENDIUM - segment applicability (Section 11.1) is not covered; the compendium only gives Segment 103 lengths and separators.

**Example:** A Toda Hora Banco Popular EBT — [TC-028129](<../full_run Nov 30/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl#L357>)<br>• Field: `test case test_objective`<br>• Actual: `EBT Data Segment (segment 103) omitted where p.407 requires it` → Expected: `Remove the test or rewrite it around a rule ATL105 states.`

**Fix:** Remove the tests or rebuild them around a transaction that needs Segment 103 (e.g. a food stamp electronic voucher).

**BRs (test cases):** A Toda Hora Banco Popular EBT (1), A Toda Hora Global EBT (1), ACS Direct EBT (1), Bank of America/Deluxe EBT (1), Deluxe EBT (1), EDS EBT (1), Lockheed Martin INS EBT (1), Northeast Coalition of States EBT (1), Southern Alliance of States EBT (1), Transactive EBT (Illinois) EBT (1), Transactive EBT (Texas) EBT (1), Walmart MDEX EBT (1), Western States EBT Association EBT (1)

### DF-18 · Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations

**Severity:** Low · **Scope:** 80 BR(s), 3,832 test case(s), 4,354 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** Completions (the capture of an Authorization Only) and the time-out reversals and cancellations of debit and PINless debit transactions send Local Date and Local Time empty. ATL105 sends it in the capture of a preauthorized transaction and asks merchants to send it on debit cancellations and time-out reversals ("should"), because BUYPASS otherwise cannot pass it to the card associations.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.388** (printed 13-48; ATL105 2026-3, PDF p.381): “The local date and local time is only sent in a POS and CAT Capture transaction.”
- **ATL105 2026-4, PDF p.388** (printed 13-48; ATL105 2026-3, PDF p.381): “Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions.”
- **ATL105 2026-4, PDF p.388** (printed 13-48; ATL105 2026-3, PDF p.381): “Debit Cancellation are handled as TORs so unless Merchant send local date and time to BUYPASS, BUYPASS cannot send the local date and time to associations.”

**ATL105 Reference Compendium v2026-5:**

- **ELEM-A-RULE-066** (compendium p.81): “Local Date and Time (49) N10 MMDDYYHHMM sent in POS and CAT Capture; should also be sent on Debit Cancellation and Timeout Reversal.”
- **SEG-RULE-016** (compendium p.38): “Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction.”

| Step | Steps |
|---|---:|
| completion | 2,753 |
| timeout reversal | 1,402 |
| cancellation | 199 |

**Example:** A Toda Hora Banco Popular Debit — [TC-027110](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl#L10>), step 2, file [TD-TC-027110.step2.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_data/TD-TC-027110.step2.timeout-reversal.json>)<br>• Field: `Segment 100 -> LocalDateandLocalTime (Element 49)`<br>• Actual: `(empty)` → Expected: `terminal local date/time (should also be sent on Debit Cancellation and Time-out Reversal)`

**Fix:** Send the terminal's local date and time (MMDDYYHHMM) in Element 49 on these steps.

**BRs (test cases):** MasterCard Credit (84), Accel Debit (82), American Express Credit (82), Discover Network Credit (82), STAR Debit (82), Visa Credit (82), Maestro Direct Debit (80), Interlink Debit (78), NYCE Debit (78), PULSE Debit (78), Shazam Debit (78), MasterCard Fleet (75), ESI Loyalty (Canada) Stored Value (53), Everywhere Gift Card Stored Value (53), First Data Standard Gift Card Stored Value (53), HRS Stored Value (53), InComm Stored Value (53), NetSpend Stored Value (53), PayPoint Stored Value (53), Safeway Stored Value (53), STAR Signature Debit Signature Debit (53), Stored Value Systems Stored Value (53), The Home Depot Gift Card Stored Value (53), Voyager Fleet (53), Wright Express Fleet (53), A Toda Hora Banco Popular Debit (50), A Toda Hora Global Debit (50), Bank of America Direct Debit (50), Bank of America PayPoint Debit (50), ConnectPay Debit (50), Credit Union 24-FID Debit (50), Jeanie Direct Debit (50), Optis (Omaha) Cycle Debit (50), Wells Fargo Direct Debit (50), Wells Fargo PayPoint Debit (50), Moneris (Canada) Credit (46), ACS WIC EBT (45), Kentucky EBT (45), Nevada EBT (45), Alliance Data Systems Proprietary (41), Car Care Proprietary (41), Citi Proprietary (41), Comdata Corporation Proprietary (41), ECA/TeleCheck Debit Proprietary (41), HSBC Direct Proprietary (41), HSBC PayPoint Proprietary (41), Optum Proprietary (41), Sinclair Proprietary (41), Sun Oil Proprietary (41), Texaco Proprietary (41), Unocal Corporation Proprietary (41), Valero Proprietary (41), Acormida (BP PayPoint) Fleet (37), BUYPASS Fleet (37), Cardlock (BP PayPoint) Fleet (37), COMDATA Fleet Fleet (37), Fleet One Fleet (37), Fleetcor2 Fleet (37), FleetCor Fleet (37), Gascard Fleet (37), Valero Fleet (37), WEX ISO Fleet (37), WEX OTR Fleet Fleet (37), A Toda Hora Banco Popular PINless POS Debit (33), A Toda Hora Global PINless POS Debit (33), Accel PINless POS Debit (33), Bank of America Direct PINless POS Debit (33), Bank of America PayPoint PINless POS Debit (33), ConnectPay PINless POS Debit (33), Credit Union 24-FID PINless POS Debit (33), Interlink PINless POS Debit (33), Jeanie Direct PINless POS Debit (33), Maestro Direct PINless POS Debit (33), NYCE PINless POS Debit (33), Optis (Omaha) Cycle PINless POS Debit (33), PULSE PINless POS Debit (33), Shazam PINless POS Debit (33), STAR PINless POS Debit (33), Wells Fargo Direct PINless POS Debit (33), Wells Fargo PayPoint PINless POS Debit (33)

### DF-19 · Subsequent Credential on File transaction without Table 049 sub-table 02 (Transaction Initiation Indicator)

**Severity:** Medium · **Scope:** 2 BR(s), 2 test case(s), 2 test data file(s) · **Confirmed by:** ATL105 spec ✅ · Compendium ✅

**What is wrong:** Two positive Credential on File purchases (entry mode 10, Table 032/08 = C) send Table 049 with another sub-table only (07 or 11) and no sub-table 02. ATL105 requires the Transaction Initiation Indicator on every subsequent COF transaction. The validator reported both; on the Visa test it also asked for MasterCard-only Table 056/09, which is wrong.

**ATL105 Message Format Specifications:**

- **ATL105 2026-4, PDF p.589** (printed Appendix I-40; ATL105 2026-3, PDF p.583): “Transaction Initiation Indicator This field indicates the entity initiating the transaction.”
- **ATL105 2026-4, PDF p.589** (printed Appendix I-40; ATL105 2026-3, PDF p.583): “This field is required for all subsequent Credential on File transactions.”

**ATL105 Reference Compendium v2026-5:**

- **VARINFO-RULE-098** (compendium p.260): “All subsequent COF txns → 049/02 present (M or C)”
- **VARINFO-RULE-057** (compendium p.258): “Subsequent COF (Visa/MC/Discover/Amex, CIT or MIT) → 032/08 = C”

**Example:** MasterCard Credit — [TC-009135](<../full_run Nov 30/mastercard_credit/test_cases/test_cases.jsonl#L250>), step 1, file [TD-TC-009135.json](<../full_run Nov 30/mastercard_credit/test_data/TD-TC-009135.json>)<br>• Field: `Segment 111 -> Table 049 sub-table 02 (Transaction Initiation Indicator)`<br>• Actual: `Table 049 = 071Y - no sub-table 02` → Expected: `049/02 = C (cardholder-initiated) or M (merchant-initiated)`

**Fix:** Add Table 049 sub-table 02 = C (cardholder-initiated) next to the other sub-table.

**BRs (test cases):** MasterCard Credit (1), Visa Credit (1)

## 4. The validator's findings — what holds and what does not

Every finding of the validator, grouped as in the earlier per-BR defect summaries (defect id and validator rule), with the verdict of this review. **Valid** findings are part of a DF defect above; **invalid as reported** findings point at a real defect for the wrong reason; **false positives** contradict ATL105; **to confirm** findings are in section 6; **kept** findings (small groups, mostly in the shared parts) were not re-checked one by one.

| Validator finding | Title | Findings | BRs | Valid | Invalid as reported | False positive | To confirm | Kept | Main outcomes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| D-11 FIELD_78 | Prompt Code is not valid | 30,779 | 93 | 0 | 0 | 30,779 | 0 | 0 | FP: Card Type is the program's own (30,779) |
| D-09 FIELD_78 | Prompt Code is not valid | 14,474 | 93 | 0 | 0 | 14,474 | 0 | 0 | FP: Card Type is the program's own (14,474) |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 12,818 | 101 | 39 | 0 | 0 | 12,779 | 0 | confirm: response code (12,779) · DF-13 (39) |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 5,853 | 72 | 2,720 | 0 | 0 | 3,133 | 0 | confirm: follow-on expiry (3,133) · DF-10 (2,720) |
| Q-03 | Quote not word for word | 5,806 | 101 | 5,806 | 0 | 0 | 0 | 0 | DF-14 (5,806) |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 3,754 | 82 | 0 | 0 | 0 | 3,754 | 0 | confirm (validator point) (3,754) |
| D-11 COF_INDICATORS_MISSING | The Credential on File indicators are missing | 3,749 | 81 | 2 | 3,340 | 296 | 111 | 0 | DF-07 (3,340) · FP: 056/09 is MasterCard only (296) · confirm: debit COF (110) |
| D-11 FIELD_2 | Account Number is not valid | 2,549 | 5 | 0 | 0 | 2,549 | 0 | 0 | FP: non-MasterCard card (2,549) |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 2,424 | 100 | 0 | 0 | 0 | 2,424 | 0 | confirm (validator point) (2,424) |
| D-11 FIELD_105_13 | Card Label (Totals) is not valid | 2,153 | 82 | 0 | 80 | 2,073 | 0 | 0 | FP: label of the program (2,073) · DF-05 (80) |
| D-09 COF_INDICATORS_MISSING | The Credential on File indicators are missing | 2,002 | 77 | 0 | 1,729 | 198 | 75 | 0 | DF-07 (1,729) · FP: 056/09 is MasterCard only (198) · confirm: debit COF (74) |
| D-09 FIELD_2 | Account Number is not valid | 1,618 | 4 | 0 | 0 | 1,618 | 0 | 0 | FP: non-MasterCard card (1,618) |
| D-01 TOTALS_FLOW_MISMATCH | Totals Request: card bucket count/amount does not match the transactions of the flow | 1,396 | 79 | 604 | 0 | 441 | 351 | 0 | DF-09 (604) · FP: AO bucket is right (434) · confirm: void of return (351) |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY exp | 1,390 | 25 | 1,390 | 0 | 0 | 0 | 0 | DF-11 (1,390) |
| S-05 | Other points to confirm | 1,047 | 43 | 0 | 0 | 0 | 1,047 | 0 | confirm (validator point) (1,047) |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign  | 589 | 86 | 0 | 0 | 0 | 589 | 0 | confirm: negative net (589) |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 434 | 63 | 0 | 0 | 0 | 434 | 0 | confirm: AO bucket (434) |
| D-11 MESSAGE_TYPE | The file is not a Financial Transaction Request | 315 | 3 | 0 | 0 | 315 | 0 | 0 | FP: valid request type (315) |
| Q-04 | Citation from an unrelated context | 294 | 64 | 294 | 0 | 0 | 0 | 0 | DF-14 (294) |
| S-03 | Segment length: ATL105 Field Separator rule of the segment is unclear | 260 | 2 | 0 | 0 | 0 | 260 | 0 | confirm (validator point) (260) |
| D-09 MESSAGE_TYPE | The file is not a Financial Transaction Request | 238 | 3 | 0 | 0 | 238 | 0 | 0 | FP: valid request type (238) |
| D-07 | Test data does not meet a rule check written in its own test case | 170 | 3 | 170 | 0 | 0 | 0 | 0 | DF-16 (170) |
| Q-01 | Quote not in ATL105 | 163 | 2 | 163 | 0 | 0 | 0 | 0 | DF-14 (163) |
| C-02 X_NEG_PREMISE | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 132 | 80 | 13 | 0 | 66 | 17 | 36 | FP: premise is in ATL105 (66) · kept (36) · confirm: fleet support (14) |
| D-11 FIELD_EMPTY | Approval Number is empty | 132 | 60 | 77 | 55 | 0 | 0 | 0 | DF-15 (77) · DF-06 (55) |
| C-08 | Same request as another test case (difference only on the device / response side) | 110 | 5 | 0 | 0 | 0 | 110 | 0 | confirm (validator point) (110) |
| D-09 X_RULE_CHECK | Test data does not meet the test case's own rule check | 60 | 2 | 0 | 0 | 0 | 0 | 60 | kept (60) |
| D-09 TABLE_005 | Table 005 value is not valid | 57 | 39 | 57 | 0 | 0 | 0 | 0 | DF-12 (57) |
| D-09 TABLE_030_MISSING | Table 030 (POS Condition Code) is missing | 51 | 39 | 0 | 39 | 0 | 9 | 3 | DF-07 (39) · confirm: debit COF (8) · kept (3) |
| Q-02 | Quote on another page | 43 | 8 | 43 | 0 | 0 | 0 | 0 | DF-14 (43) |
| D-15 X_BOUNDARY_NOT_AT_LIMIT | Positive boundary test: the value is not at the documented limit or is not a valid value | 35 | 12 | 0 | 0 | 0 | 0 | 35 | kept (35) |
| D-09 CARD_DATA_MISSING | The card data is empty (Card Discretionary Block Data) | 19 | 17 | 0 | 0 | 0 | 0 | 19 | kept (19) |
| D-11 DEBIT_COMPLETION_TOR | A Time-out Reversal is sent for a debit Completion | 12 | 2 | 12 | 0 | 0 | 0 | 0 | DF-06 (12) |
| D-02 X_OPTIONAL_FIELD_CONDITION | Optional Segment 100 fields filled with invalid values or with values whose conditions do  | 9 | 1 | 0 | 0 | 0 | 0 | 9 | kept (9) |
| D-09 FIELD_105_15 | Card Type Total Amount (Totals) is not valid | 8 | 1 | 0 | 0 | 0 | 0 | 8 | kept (8) |
| D-09 FIELD_105_13 | Card Label (Totals) is not valid | 8 | 2 | 0 | 0 | 0 | 0 | 8 | kept (8) |
| D-09 FIELD_105_16 | Card Type Total Count (Totals) is not valid | 7 | 1 | 0 | 0 | 0 | 0 | 7 | kept (7) |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | 6 | 5 | 0 | 0 | 0 | 0 | 6 | kept (6) |
| C-01 | Same request as another test case but a different expected result | 3 | 1 | 0 | 0 | 0 | 0 | 3 | kept (3) |
| D-09 VARINFO_LENGTH | Table 005 length is wrong | 3 | 3 | 0 | 0 | 0 | 0 | 3 | kept (3) |
| D-11 TABLE_005 | Table 005 value is not valid | 2 | 1 | 2 | 0 | 0 | 0 | 0 | DF-12 (2) |
| D-09 TERMINAL_CAPABILITY_CONFLICT | The terminal is described two different ways in the same message | 2 | 2 | 0 | 0 | 0 | 0 | 2 | kept (2) |
| D-15 FIELD_105_44 | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| D-15 FIELD_105_105 | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| D-09 TOTALS_SEGMENTS | The Totals Request carries the wrong segments | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| D-15 X_RULE_CHECK | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| D-15 X_BOUNDARY_INVALID_VALUE | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| D-15 FIELD_191 | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| D-12 | Another data segment is longer than its ATL105 maximum or breaks its TLV layout | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| D-09 X_TD_DIFFERS_FROM_TC | Variable Information Data Segment is in the test case but not in the test data | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| C-10 | Positive test does not send the condition it claims (table, segment or field value) | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |
| D-09 TOTALS_FLOW_MISMATCH | The totals do not match the transactions of the flow | 1 | 1 | 0 | 0 | 0 | 0 | 1 | kept (1) |

**Why findings were rejected:**

| Validator finding | Verdict | Findings | TCs | BRs | Reason (ATL105 spec / compendium) |
|---|---|---:|---:|---:|---|
| Prompt Code not valid: Card Type is not 020 (Credit) | False positive | 45,253 | 30,665 | 93 | Appendix E lists 011, 073, 001, 050, 041, 078, 040, 070, 080 for these programs (spec p.521-522; CODE-RULE-003, compendium p.274-275); the real Card Type errors are DF-01 to DF-04 |
| COF indicators / Table 030 missing on a non-credit program | Invalid as reported | 5,108 | 3,203 | 73 | invalid as reported - entry mode 10 itself is not allowed for the program (DF-07) |
| Account Number not in the MasterCard BIN range | False positive | 4,167 | 2,610 | 5 | Amex, Discover and Visa test cards are checked against the MasterCard range; neither reference has such a rule for these programs |
| Card Label (Totals) is not CC | False positive | 2,073 | 2,073 | 81 | DB, EF, FL, PR, CK, TE, DS, AO are the labels of these programs (spec p.372-373; ELEM-A-RULE-039) |
| File is not a Financial Transaction Request | False positive | 553 | 452 | 3 | Loyalty and ECA/TeleCheck Service requests are their own request types (spec Chapter 11.2 / 11.3) |
| Table 056 sub-table 09 missing (Amex, Discover, Visa) | False positive | 494 | 290 | 3 | 056/09 is for the MasterCard card type only (spec p.144; VARINFO-RULE-134) |
| Totals: leave out the AO bucket (Authorization Only → Totals) | False positive | 434 | 434 | 63 | the grand total excludes AO; the AO bucket itself is reported - count 00001, amount 00001500, grand total 00000000 is right (spec p.72; CODE-RULE-053) |
| Card Label not CC on eWIC (EF) / ECA (CK) | Invalid as reported | 80 | 80 | 4 | invalid as reported - the label is wrong, but must be EWIC / ECA (DF-05) |
| Negative premise 'Mail/Phone Reversal not supported' not in ATL105 | False positive | 66 | 66 | 66 | the Chapter 10 support lists of these programs do not include Mail/Phone Reversal, so the premise is in ATL105 |
| Approval Number empty on an unsupported standalone reversal / cancellation | Invalid as reported | 55 | 55 | 34 | invalid as reported - the transaction is not supported for the program (DF-06) |
| Totals: ECA/TeleCheck purchase amount read as $0.00 | False positive | 6 | 6 | 1 | the request sends Nonfuel Amount 1500; the validator misread the ECA layout (the label is wrong - DF-05) |
| Totals mismatch on a Totals-only test | False positive | 1 | 1 | 1 | no transaction in the test case to compare with |

| Result | Findings |
|---|---:|
| Valid | 11,392 |
| Kept as reported (not re-checked) | 209 |
| Invalid as reported | 5,243 |
| False positive | 53,047 |
| To confirm | 25,093 |
| Not a defect (awaited value, intended violation, information) | 179,661 |
| **Total** | **274,645** |

## 5. Rules checked over the whole run and met

| What was checked | ATL105 spec | Compendium | Checked | Exceptions | Result |
|---|---|---|---:|---:|---|
| Prompt Code = Appendix G Transaction Type + Appendix E Card Type (positive tests) | Element 78, App. E/G | CODE-RULE-003 | 37,515 | 0 | every code exists (wrong-program codes: DF-01 to DF-04) |
| PIN block on debit / EBT original transactions | 10.2.1.3, 10.5.1.2 | ELEM-A-RULE-054 | 8,240 | 0 | met |
| Entry mode of follow-ons = original (02 after a 90 original) | App. J note 1 | CODE-RULE-022, CODE-RULE-023 | 10,113 | 0 | met |
| Authorization Only cancellation keeps Card Type and Sequence Number | 10.2.2.2, Element 5 | ELEM-A-RULE-027 | 666 | 0 | met |
| Table 032/08 on every follow-on of a credit COF original | App. I-26 | VARINFO-RULE-058 | all credit COF flows | 0 | met |
| Table 049/02 on every subsequent credit COF request | App. I-40 | VARINFO-RULE-098 | 659 | 2 | 2 exceptions → DF-19 |
| Table 030 on EMV requests (positive tests) | App. I-19 | VARINFO-RULE-044 | 6,015 | 0 | met (follow-ons: point to confirm) |
| Table 056/09 only for MasterCard, values C101-C104 / M101-M104 | App. I | VARINFO-RULE-134 | 256 | 0 | met |
| Table 013 (recurring / installment) only with Card Type 020 | App. I | VARINFO-RULE-025, CODE-RULE-007 | 8 | 0 | met |
| Table 032 sub-table 11 (reserved in v2026-5) not used | App. I | VARINFO-RULE-167 | all Table 032 | 0 | met |
| Totals Prompt Code 990 and Hardware Version length 4 or 8 | 12.6 | SEG-RULE-053, SEG-RULE-056 | 4,081 | 0 | met |
| Card Label is a valid code; Card Type Total Count 00001-99999 | Elements 13, 16 | ELEM-A-RULE-039, ELEM-A-RULE-041 | 3,344 | 0 | met (wrong-program labels: DF-05) |
| Nonfuel Amount at most 7 digits (8 for Amex) | Element 58 | ELEM-A-RULE-060 | 36,007 | 0 | met |

## 6. Points to confirm with BUYPASS / SME

| Point | Why it is open | TCs | BRs |
|---|---|---:|---:|
| Expected Response Code of reversal / time-out reversal / return / totals steps | Element 83 gives no single approval code for these transactions (spec p.404; ELEM-A-RULE-090) | 12,370 | 101 |
| Card Type of programs without an own Appendix E code (or with another name) | proprietary BRs on 050 Valero, check BRs on 041 Certegy, stored value on 078 Phone (079 Stored value?), several fleet BRs on 001 - list below | 12,245 | 30 |
| Expiry format of a stored credential (entry mode 10) (validator S-01) | ATL105 gives MMYY for a keyed card and YYMM for follow-ons, nothing for entry mode 10; moot for the programs of DF-07, open for the credit BRs | 3,754 | 82 |
| Table 030 on follow-ons of EMV / COF originals | required for all EMV and COF transactions (spec App. I-19, p.568; VARINFO-RULE-044); the follow-ons keep entry mode 05/07/10 but carry no chip data. All EMV requests do send it | 2,694 | 83 |
| Follow-on expiry MMYY vs YYMM on EBT, fleet (other than MasterCard Fleet) and proprietary | ATL105 states YYMM only for credit, debit and stored value follow-ons (10.1.8.2, 10.2.5.2, 10.7.6); not in the compendium | 2,532 | 42 |
| 'Different terminal' negative tests use a generated terminal (validator C-07) | a second real terminal of the merchant is needed so that the decline proves the same-device rule | 2,424 | 100 |
| Completion of an EMV Authorization Only carries no chip data (validator S-05) | confirm whether EMV data (and Table 030) is sent on the completion | 677 | 28 |
| Merchandise Return → Totals: negative net amount | a return is +count / −amount (spec p.72; CODE-RULE-052), but Card Type Total Amount is unsigned 00000000-99999999 (ELEM-A-RULE-041) | 589 | 86 |
| Balance Inquiry on debit and EBT food stamp cards | Appendix G describes Balance Inquiry for credit, EBT cash benefits and stored value (spec p.546, compendium p.277) while Chapter 10 supports debit and food stamp balance inquiries | 466 | 33 |
| AO bucket after the authorization is completed | the grand total excludes AO (CODE-RULE-053); ATL105 does not say whether the AO count stays after the completion | 434 | 63 |
| Walmart MDEX tested as EBT (073) | Appendix C types Walmart MDEX as WIC (spec p.512, compendium p.270), but Section 10.5.5.4 does not list it as an eWIC authorizer | 365 | 1 |
| Merchandise Return → Void of the Return → Totals (count 00001, amount 0) | Section 9.2 / CODE-RULE-052 give no rule for a void of a return; under either reading the count would be 0 - likely a defect | 351 | 56 |
| Discover Authorization Only flows without Table 082 | VARINFO-RULE-195 (new in v2026-5) makes Table 082 mandatory for a Discover Original/Estimated Authorization and its follow-ons; the run has no incremental-authorization series | 296 | 1 |
| PINless: Card Type the request is presented with, and the totals label (CC / DB) | PINless is "presented as credit" and the response's Table 018 says how it was processed (ADDINFO-RULE-026, ADDINFO-RULE-027) | 272 | 17 |
| Partial-approval tests need a partial-approval test card (validator S-05) | client test card / simulator rule | 194 | 5 |
| Completion of a Mail/Phone Authorization Only: Transaction Type 6 or 0 (validator S-05) | Appendix G names a completion code only for POS (0) and customer-activated (4) purchases | 175 | 18 |
| Segment length: Field Separator rule of the segment unclear (validator S-03) | recalculate under both readings; BUYPASS to confirm | 159 | 2 |
| Credential on File on Accel Debit, STAR Debit, STAR Signature Debit Signature Debit, Shared part: Data Element Validation | Element 12 / ELEM-A-RULE-127 (new in v2026-5) describe Accel and STAR COF transactions, while Appendix J note 2 / CODE-RULE-024 limit entry mode 10 to credit | 120 | 4 |
| Same request as another test case (validator C-08) | the difference can only be on the device / response side | 110 | 5 |
| Initial Credential on File set-ups (Table 032/08 = I) on programs that cannot send entry mode 10 | ATL105 does not restrict the initial indicator by brand (spec App. I-26, p.575; VARINFO-RULE-056) - only entry mode 10 (DF-07) | 87 | 58 |
| Credential on File on MasterCard Fleet (card type 080) | ATL105 lists MasterCard Fleet among the electronic credit cards (10.1.8, spec p.94) but types 080 as Fleet (Appendix E, spec p.519; compendium p.273), and Appendix J note 2 / CODE-RULE-024 name only Visa, MasterCard, Discover and Amex credit for entry mode 10. If BUYPASS allows it, the COF rules apply (TC-013595 has no Table 049/02) | 57 | 1 |
| Fleet: 'Mail/Phone Reversal not supported' premise | fleet transaction support is in the Petroleum Industry Processing Specifications, not in ATL105 | 14 | 14 |
| eWIC: 'EBT Data Segment omitted → declined' | eWIC carries WIC Product Data in Segment 103 (10.5.5.6) | 3 | 3 |
| Totals bucket sent with count 00000 (validator S-05, one shared-part test) | a bucket with no data is not sent (SEG-RULE-058) | 1 | 1 |

Card Types to confirm per BR:

| BR | Question |
|---|---|
| Acormida (BP PayPoint) Fleet | 001 (BUYPASS fleet) sent; no Acormida code in Appendix E - confirm |
| Alliance Data Systems Proprietary | 050 (Valero Energy Corporation) sent; no ADS code in Appendix E - 056 Generic proprietary? |
| BUYCheck Check | 041 (Certegy) sent; no BUYCheck code in Appendix E - 045 Generic check? |
| COMDATA Fleet Fleet | 001 (BUYPASS fleet) sent; Appendix E lists 094 COMDATA Card (Table Load list only) - confirm |
| Cardlock (BP PayPoint) Fleet | 001 (BUYPASS fleet) sent; Appendix E has 083 Cardlock Fuel System, Inc. fleet - confirm it is this program |
| Citi Proprietary | 050 (Valero Energy Corporation) sent; no Citi code in Appendix E - 056 Generic proprietary? |
| Comdata Corporation Proprietary | 050 (Valero Energy Corporation) sent; Appendix E lists COMDATA codes 094-096 only for Table Load - confirm |
| ECA/TeleCheck Debit Proprietary | 050 (Valero Energy Corporation) sent; no ECA/TeleCheck Debit code in Appendix E - confirm |
| ESI Loyalty (Canada) Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| Everywhere Gift Card Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| First Data Standard Gift Card Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| FleetCor Fleet | 001 (BUYPASS fleet) sent; no FleetCor code in Appendix E - confirm |
| Fleetcor2 Fleet | 001 (BUYPASS fleet) sent; no Fleetcor2 code in Appendix E - confirm |
| HRS Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| HSBC Direct Proprietary | 050 (Valero Energy Corporation) sent; no HSBC code in Appendix E - 056 Generic proprietary? |
| HSBC PayPoint Proprietary | 050 (Valero Energy Corporation) sent; no HSBC code in Appendix E - 056 Generic proprietary? |
| InComm Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| LML Check Service Check | 041 (Certegy) sent; no LML code in Appendix E - 045 Generic check? |
| NetSpend Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| Optum Proprietary | 050 (Valero Energy Corporation) sent; no Optum code in Appendix E - 056 Generic proprietary? |
| PayPoint Check | 041 (Certegy) sent; no PayPoint check code in Appendix E - 045 Generic check? |
| PayPoint Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| Safeway Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| Stored Value Systems Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| Sun Oil Proprietary | 050 (Valero Energy Corporation) sent; Appendix E has 085 Sunoco - confirm Sun Oil = Sunoco |
| Texaco Proprietary | 050 (Valero Energy Corporation) sent; no Texaco code in Appendix E - 056 Generic proprietary? |
| The Home Depot Gift Card Stored Value | 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses |
| WEX ISO Fleet | 001 (BUYPASS fleet) sent; Appendix E has 059 Wright Express (WEX) - confirm for WEX ISO |
| WEX OTR Fleet Fleet | 001 (BUYPASS fleet) sent; Appendix E lists 092 WEX OTR Card (Table Load list only) - confirm |
| Walmart MDEX EBT | 073 (EBT food stamps) sent; Appendix C types Walmart MDEX as WIC, but 10.5.5.4 does not list it as an eWIC authorizer - confirm |

## 7. Not defects and findings kept as reported

| Id | Meaning | Findings | TCs |
|---|---|---:|---:|
| I-12 | Declared stand-in value (test_data_meta) until the client supplies it | 89,431 | 26,441 |
| I-01 | Terminal Identifier is a generated placeholder | 37,246 | 37,246 |
| INFO | Information | 20,706 | 16,869 |
| I-04 | EMV chip data generated, not from a card | 19,915 | 8,028 |
| N-01 | Intended violation of a negative test (correct) | 6,123 | 5,903 |
| I-05 | Totals device versions are placeholders | 4,146 | 4,146 |
| V-01 | Validator rule not applicable (checked) | 1,451 | 1,391 |
| SCOPE | Request type not checked field by field | 477 | 477 |
| I-06 | Synthesized optional segment content | 157 | 108 |
| I-10 | Claimed table awaited from the client | 8 | 8 |
| I-08 | No test data yet | 1 | 1 |

Validator findings kept as reported (209 findings, 171 test cases, 42 parts):

| Validator id | Rule | Findings | TCs |
|---|---|---:|---:|
| D-09 | X_RULE_CHECK | 60 | 36 |
| C-02 | X_NEG_PREMISE | 36 | 36 |
| D-15 | X_BOUNDARY_NOT_AT_LIMIT | 35 | 35 |
| D-09 | CARD_DATA_MISSING | 19 | 19 |
| D-02 | X_OPTIONAL_FIELD_CONDITION | 9 | 9 |
| D-09 | FIELD_105_13 | 8 | 8 |
| D-09 | FIELD_105_15 | 8 | 8 |
| D-09 | FIELD_105_16 | 7 | 7 |
| C-03 | READY_WITH_PLACEHOLDER | 6 | 6 |
| C-01 | X_SAME_REQUEST_DIFFERENT_OUTCOME | 3 | 3 |
| D-09 | TABLE_030_MISSING | 3 | 3 |
| D-09 | VARINFO_LENGTH | 3 | 3 |
| D-09 | TERMINAL_CAPABILITY_CONFLICT | 2 | 2 |
| C-10 | X_CONDITION_NOT_SENT | 1 | 1 |
| D-09 | TOTALS_FLOW_MISMATCH | 1 | 1 |
| D-09 | TOTALS_SEGMENTS | 1 | 1 |
| D-09 | X_TD_DIFFERS_FROM_TC | 1 | 1 |
| D-12 | X_SEG_MAX | 1 | 1 |
| D-15 | FIELD_105_105 | 1 | 1 |
| D-15 | FIELD_105_44 | 1 | 1 |
| D-15 | FIELD_191 | 1 | 1 |
| D-15 | X_BOUNDARY_INVALID_VALUE | 1 | 1 |
| D-15 | X_RULE_CHECK | 1 | 1 |

## 8. Changes compared with the two earlier reports

- The spec report (DF-01 to DF-18) and the compendium report (CD-01 to CD-14) are merged; the 12 defect types they shared had identical test cases and keep their DF numbers (CD-14 is now DF-19, CD-11 is part of DF-06).
- **DF-19 added** (2 test cases): the spec states the same rule as the compendium (App. I-40); the spec report had missed it. The validator's finding on the Visa test is now counted as valid (DF-19) instead of a false positive; only its extra demand for the MasterCard-only Table 056/09 is wrong.
- **98 initial Credential on File set-ups removed from DF-07 / CD-07** and listed as points to confirm: ATL105 restricts entry mode 10, not the initial indicator (11 of them are MasterCard Fleet tests, see the next point).
- **MasterCard Fleet Credential on File (46 test cases with entry mode 10) moved from DF-07 / CD-07 to a point to confirm**: ATL105 10.1.8 lists MasterCard Fleet among the electronic credit cards, while Appendix E types 080 as Fleet.
- Validator "Table 030 missing" findings on Accel/STAR debit COF tests are now points to confirm (not invalid), and three in the shared part are kept as reported.

## 9. How to verify

- Every quote is on its own line: `ATL105 2026-4, PDF p.N (… ATL105 2026-3, PDF p.M): “quote”` or `RULE-ID (compendium p.N): “quote”`. `python knowledge_base/atl105_kb.py check-citations <this file>` re-checks them; `rule <RULE-ID>`, `page <N>` and `spec-find "<words>"` show the sources.
- Each defect gives one example test case (linked to its line in `test_cases.jsonl`) and test data file; Appendix A lists every affected test case per BR; the CSV lists every affected step with field, actual and expected value.

## Appendix A. Affected test cases per BR

`TC-A–TC-B` = every test case of the BR from TC-A to TC-B.

### A.1 A Toda Hora Banco Popular Debit (`a_toda_hora_banco_popular_debit`)

Authorizer code (Appendix C): 70 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-027199, TC-027211, TC-027212, TC-027214, TC-027238, TC-027273, TC-027308 | [TD-TC-027199.step3.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_data/TD-TC-027199.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-027204, TC-027243, TC-027278, TC-027313 | [TD-TC-027204.step3.totals.json](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_data/TD-TC-027204.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-027408 | [TD-TC-027408.json](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_data/TD-TC-027408.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-027176, TC-027184, TC-027194, TC-027215, TC-027223, TC-027233, TC-027250, TC-027258, TC-027268, TC-027285, TC-027293, TC-027303, TC-027407–TC-027413 | TC-027176: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-027110, TC-027113–TC-027115, TC-027128, TC-027131–TC-027133, TC-027146, TC-027149–TC-027151, TC-027164, TC-027167–TC-027169, TC-027174, TC-027175, TC-027196–TC-027201, TC-027203, TC-027204, TC-027235–TC-027240, TC-027242, TC-027243, TC-027270–TC-027275, TC-027277, TC-027278, TC-027305–TC-027310, TC-027312, TC-027313 | [TD-TC-027110.step2.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_banco_popular_debit/test_data/TD-TC-027110.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.2 A Toda Hora Banco Popular EBT (`a_toda_hora_banco_popular_ebt`)

Authorizer code (Appendix C): 38 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-027827–TC-027829, TC-027831, TC-027832 | [TD-TC-027827.json](<../full_run Nov 30/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027827.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-027932–TC-027964, TC-028049–TC-028055, TC-028085, TC-028086 | [TD-TC-027932.json](<../full_run Nov 30/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027932.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-027721, TC-027727, TC-027728, TC-027736, TC-027758, TC-027764, TC-027765, TC-027773, TC-027794, TC-027801, TC-027809, TC-027833, TC-027840, TC-027848, TC-027866, TC-027873, TC-027881, TC-027899, TC-027906, TC-027914, TC-027932, TC-027939, TC-027947, TC-027965, TC-027972, TC-027980, TC-028128, TC-028130–TC-028137, TC-028139 | TC-027721: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-028129 | TC-028129: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.3 A Toda Hora Banco Popular PINless POS Debit (`a_toda_hora_banco_popular_pinless_debit`)

Authorizer code (Appendix C): 70 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-027414–TC-027719 | [TD-TC-027414.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027414.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-027505–TC-027507, TC-027509, TC-027511, TC-027513 | [TD-TC-027505.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027505.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-027598–TC-027625, TC-027674–TC-027676 | [TD-TC-027598.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027598.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-027542–TC-027596, TC-027668–TC-027673, TC-027684, TC-027685, TC-027693, TC-027694, TC-027700, TC-027701, TC-027707, TC-027708 | [TD-TC-027542.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027542.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-027426, TC-027427, TC-027431–TC-027436, TC-027458, TC-027459, TC-027464–TC-027469, TC-027488, TC-027489, TC-027493–TC-027498, TC-027525, TC-027526, TC-027530–TC-027535, TC-027553, TC-027554, TC-027558–TC-027563, TC-027581, TC-027582, TC-027586–TC-027591, TC-027609, TC-027610, TC-027613–TC-027618, TC-027637, TC-027638, TC-027642–TC-027647 | [TD-TC-027426.step2.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027426.step2.timeout-reversal.json>): `0230` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-027426, TC-027427, TC-027431–TC-027437, TC-027458, TC-027459, TC-027464–TC-027470, TC-027488, TC-027489, TC-027493–TC-027499, TC-027525, TC-027526, TC-027530–TC-027536, TC-027637, TC-027638, TC-027642–TC-027648, TC-027655, TC-027659, TC-027663, TC-027666, TC-027678, TC-027710–TC-027716 | [TD-TC-027426.step1.purchase.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027426.step1.purchase.json>): `0230` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-027415, TC-027421, TC-027422, TC-027428, TC-027447, TC-027453, TC-027454, TC-027460, TC-027477, TC-027484, TC-027490, TC-027514, TC-027521, TC-027527, TC-027542, TC-027549, TC-027555, TC-027570, TC-027577, TC-027583, TC-027598, TC-027605, TC-027611, TC-027626, TC-027633, TC-027639, TC-027710–TC-027716, TC-027719 | TC-027415: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-027431, TC-027434–TC-027436, TC-027464, TC-027467–TC-027469, TC-027493, TC-027496–TC-027498, TC-027511, TC-027530, TC-027533–TC-027535, TC-027558, TC-027561–TC-027563, TC-027586, TC-027589–TC-027591, TC-027613, TC-027616–TC-027618, TC-027642, TC-027645–TC-027647 | [TD-TC-027431.step2.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027431.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.4 A Toda Hora Global Debit (`a_toda_hora_global_debit`)

Authorizer code (Appendix C): 78 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-039848, TC-039860, TC-039861, TC-039863, TC-039887, TC-039922, TC-039957 | [TD-TC-039848.step3.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_global_debit/test_data/TD-TC-039848.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-039853, TC-039892, TC-039927, TC-039962 | [TD-TC-039853.step3.totals.json](<../full_run Nov 30/a_toda_hora_global_debit/test_data/TD-TC-039853.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-040057 | [TD-TC-040057.json](<../full_run Nov 30/a_toda_hora_global_debit/test_data/TD-TC-040057.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-039825, TC-039833, TC-039843, TC-039864, TC-039872, TC-039882, TC-039899, TC-039907, TC-039917, TC-039934, TC-039942, TC-039952, TC-040056–TC-040062 | TC-039825: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-039759, TC-039762–TC-039764, TC-039777, TC-039780–TC-039782, TC-039795, TC-039798–TC-039800, TC-039813, TC-039816–TC-039818, TC-039823, TC-039824, TC-039845–TC-039850, TC-039852, TC-039853, TC-039884–TC-039889, TC-039891, TC-039892, TC-039919–TC-039924, TC-039926, TC-039927, TC-039954–TC-039959, TC-039961, TC-039962 | [TD-TC-039759.step2.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_global_debit/test_data/TD-TC-039759.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.5 A Toda Hora Global EBT (`a_toda_hora_global_ebt`)

Authorizer code (Appendix C): 63 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-040476–TC-040478, TC-040480, TC-040481 | [TD-TC-040476.json](<../full_run Nov 30/a_toda_hora_global_ebt/test_data/TD-TC-040476.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-040581–TC-040613, TC-040698–TC-040704, TC-040734, TC-040735 | [TD-TC-040581.json](<../full_run Nov 30/a_toda_hora_global_ebt/test_data/TD-TC-040581.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-040370, TC-040376, TC-040377, TC-040385, TC-040407, TC-040413, TC-040414, TC-040422, TC-040443, TC-040450, TC-040458, TC-040482, TC-040489, TC-040497, TC-040515, TC-040522, TC-040530, TC-040548, TC-040555, TC-040563, TC-040581, TC-040588, TC-040596, TC-040614, TC-040621, TC-040629, TC-040777, TC-040779–TC-040786, TC-040788 | TC-040370: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-040778 | TC-040778: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.6 A Toda Hora Global PINless POS Debit (`a_toda_hora_global_pinless_debit`)

Authorizer code (Appendix C): 78 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-040063–TC-040368 | [TD-TC-040063.json](<../full_run Nov 30/a_toda_hora_global_pinless_debit/test_data/TD-TC-040063.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-040154–TC-040156, TC-040158, TC-040160, TC-040162 | [TD-TC-040154.json](<../full_run Nov 30/a_toda_hora_global_pinless_debit/test_data/TD-TC-040154.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-040247–TC-040274, TC-040323–TC-040325 | [TD-TC-040247.json](<../full_run Nov 30/a_toda_hora_global_pinless_debit/test_data/TD-TC-040247.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-040191–TC-040245, TC-040317–TC-040322, TC-040333, TC-040334, TC-040342, TC-040343, TC-040349, TC-040350, TC-040356, TC-040357 | [TD-TC-040191.json](<../full_run Nov 30/a_toda_hora_global_pinless_debit/test_data/TD-TC-040191.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-040075, TC-040076, TC-040080–TC-040085, TC-040107, TC-040108, TC-040113–TC-040118, TC-040137, TC-040138, TC-040142–TC-040147, TC-040174, TC-040175, TC-040179–TC-040184, TC-040202, TC-040203, TC-040207–TC-040212, TC-040230, TC-040231, TC-040235–TC-040240, TC-040258, TC-040259, TC-040262–TC-040267, TC-040286, TC-040287, TC-040291–TC-040296 | [TD-TC-040075.step2.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_global_pinless_debit/test_data/TD-TC-040075.step2.timeout-reversal.json>): `0229` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-040075, TC-040076, TC-040080–TC-040086, TC-040107, TC-040108, TC-040113–TC-040119, TC-040137, TC-040138, TC-040142–TC-040148, TC-040174, TC-040175, TC-040179–TC-040185, TC-040286, TC-040287, TC-040291–TC-040297, TC-040304, TC-040308, TC-040312, TC-040315, TC-040327, TC-040359–TC-040365 | [TD-TC-040075.step1.purchase.json](<../full_run Nov 30/a_toda_hora_global_pinless_debit/test_data/TD-TC-040075.step1.purchase.json>): `0229` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-040064, TC-040070, TC-040071, TC-040077, TC-040096, TC-040102, TC-040103, TC-040109, TC-040126, TC-040133, TC-040139, TC-040163, TC-040170, TC-040176, TC-040191, TC-040198, TC-040204, TC-040219, TC-040226, TC-040232, TC-040247, TC-040254, TC-040260, TC-040275, TC-040282, TC-040288, TC-040359–TC-040365, TC-040368 | TC-040064: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-040080, TC-040083–TC-040085, TC-040113, TC-040116–TC-040118, TC-040142, TC-040145–TC-040147, TC-040160, TC-040179, TC-040182–TC-040184, TC-040207, TC-040210–TC-040212, TC-040235, TC-040238–TC-040240, TC-040262, TC-040265–TC-040267, TC-040291, TC-040294–TC-040296 | [TD-TC-040080.step2.timeout-reversal.json](<../full_run Nov 30/a_toda_hora_global_pinless_debit/test_data/TD-TC-040080.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.7 Accel Debit (`accel_debit`)

Authorizer code (Appendix C): 19/69 · Card Types sent: 011 (715) · 446 test cases, 766 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 9 | TC-019508, TC-019509, TC-019511, TC-019736, TC-019757, TC-019777, TC-019794, TC-019811, TC-019828 | [TD-TC-019508.json](<../full_run Nov 30/accel_debit/test_data/TD-TC-019508.json>): `expected approved` → `not supported for this card program (ATL105 10.2.2)` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-019743, TC-019764, TC-019782, TC-019799, TC-019816, TC-019833 | [TD-TC-019743.step3.totals.json](<../full_run Nov 30/accel_debit/test_data/TD-TC-019743.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-019470, TC-019477, TC-019478, TC-019489, TC-019513, TC-019520, TC-019521, TC-019532, TC-019550, TC-019558, TC-019569, TC-019585, TC-019593, TC-019604, TC-019620, TC-019628, TC-019639, TC-019655, TC-019663, TC-019674, TC-019691, TC-019699, TC-019710, TC-019960–TC-019966, TC-019968–TC-019974 | TC-019470: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 82 | TC-019492, TC-019495–TC-019497, TC-019536, TC-019539–TC-019541, TC-019572, TC-019575–TC-019577, TC-019607, TC-019610–TC-019612, TC-019642, TC-019645–TC-019647, TC-019677, TC-019680–TC-019682, TC-019713, TC-019716–TC-019718, TC-019726, TC-019727, TC-019733–TC-019740, TC-019742, TC-019743, TC-019754–TC-019761, TC-019763, TC-019764, TC-019774–TC-019779, TC-019781, TC-019782, TC-019791–TC-019796, TC-019798, TC-019799, TC-019808–TC-019813, TC-019815, TC-019816, TC-019825–TC-019830, TC-019832, TC-019833 | [TD-TC-019492.step2.timeout-reversal.json](<../full_run Nov 30/accel_debit/test_data/TD-TC-019492.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.8 Accel PINless POS Debit (`accel_pinless_debit`)

Authorizer code (Appendix C): 19/69 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-019975–TC-020280 | [TD-TC-019975.json](<../full_run Nov 30/accel_pinless_debit/test_data/TD-TC-019975.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-020066–TC-020068, TC-020070, TC-020072, TC-020074 | [TD-TC-020066.json](<../full_run Nov 30/accel_pinless_debit/test_data/TD-TC-020066.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-020159–TC-020186, TC-020235–TC-020237 | [TD-TC-020159.json](<../full_run Nov 30/accel_pinless_debit/test_data/TD-TC-020159.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-020103–TC-020157, TC-020229–TC-020234, TC-020245, TC-020246, TC-020254, TC-020255, TC-020261, TC-020262, TC-020268, TC-020269 | [TD-TC-020103.json](<../full_run Nov 30/accel_pinless_debit/test_data/TD-TC-020103.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-019987, TC-019988, TC-019992–TC-019997, TC-020019, TC-020020, TC-020025–TC-020030, TC-020049, TC-020050, TC-020054–TC-020059, TC-020086, TC-020087, TC-020091–TC-020096, TC-020114, TC-020115, TC-020119–TC-020124, TC-020142, TC-020143, TC-020147–TC-020152, TC-020170, TC-020171, TC-020174–TC-020179, TC-020198, TC-020199, TC-020203–TC-020208 | [TD-TC-019987.step2.timeout-reversal.json](<../full_run Nov 30/accel_pinless_debit/test_data/TD-TC-019987.step2.timeout-reversal.json>): `0132` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-019987, TC-019988, TC-019992–TC-019998, TC-020019, TC-020020, TC-020025–TC-020031, TC-020049, TC-020050, TC-020054–TC-020060, TC-020086, TC-020087, TC-020091–TC-020097, TC-020198, TC-020199, TC-020203–TC-020209, TC-020216, TC-020220, TC-020224, TC-020227, TC-020239, TC-020271–TC-020277 | [TD-TC-019987.step1.purchase.json](<../full_run Nov 30/accel_pinless_debit/test_data/TD-TC-019987.step1.purchase.json>): `0132` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-019976, TC-019982, TC-019983, TC-019989, TC-020008, TC-020014, TC-020015, TC-020021, TC-020038, TC-020045, TC-020051, TC-020075, TC-020082, TC-020088, TC-020103, TC-020110, TC-020116, TC-020131, TC-020138, TC-020144, TC-020159, TC-020166, TC-020172, TC-020187, TC-020194, TC-020200, TC-020271–TC-020277, TC-020280 | TC-019976: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-019992, TC-019995–TC-019997, TC-020025, TC-020028–TC-020030, TC-020054, TC-020057–TC-020059, TC-020072, TC-020091, TC-020094–TC-020096, TC-020119, TC-020122–TC-020124, TC-020147, TC-020150–TC-020152, TC-020174, TC-020177–TC-020179, TC-020203, TC-020206–TC-020208 | [TD-TC-019992.step2.timeout-reversal.json](<../full_run Nov 30/accel_pinless_debit/test_data/TD-TC-019992.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.9 Acormida (BP PayPoint) Fleet (`acormida_bp_paypoint_fleet`)

Authorizer code (Appendix C): 31 · Card Types sent: 001 (581) · 378 test cases, 619 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 49 | TC-024322–TC-024353, TC-024440–TC-024451, TC-024502–TC-024509, TC-024577 | [TD-TC-024322.json](<../full_run Nov 30/acormida_bp_paypoint_fleet/test_data/TD-TC-024322.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-024396, TC-024409, TC-024422, TC-024435, TC-024448, TC-024460 | [TD-TC-024396.step3.totals.json](<../full_run Nov 30/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-024567, TC-024573 | [TD-TC-024567.json](<../full_run Nov 30/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 35 | TC-024183, TC-024190, TC-024199, TC-024222, TC-024229, TC-024238, TC-024255, TC-024262, TC-024271, TC-024288, TC-024295, TC-024304, TC-024321, TC-024328, TC-024337, TC-024354, TC-024361, TC-024370, TC-024561–TC-024577 | TC-024183: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-024219, TC-024581, TC-024590 | [TD-TC-024219.json](<../full_run Nov 30/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-024387, TC-024391–TC-024396, TC-024404–TC-024409, TC-024417–TC-024422, TC-024430–TC-024435, TC-024443–TC-024448, TC-024455–TC-024460 | [TD-TC-024387.step2.completion.json](<../full_run Nov 30/acormida_bp_paypoint_fleet/test_data/TD-TC-024387.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 001 (BUYPASS fleet) sent; no Acormida code in Appendix E - confirm.

### A.10 ACS Direct EBT (`acs_direct_ebt`)

Authorizer code (Appendix C): 79 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-046108–TC-046110, TC-046112, TC-046113 | [TD-TC-046108.json](<../full_run Nov 30/acs_direct_ebt/test_data/TD-TC-046108.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-046213–TC-046245, TC-046330–TC-046336, TC-046366, TC-046367 | [TD-TC-046213.json](<../full_run Nov 30/acs_direct_ebt/test_data/TD-TC-046213.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-046002, TC-046008, TC-046009, TC-046017, TC-046039, TC-046045, TC-046046, TC-046054, TC-046075, TC-046082, TC-046090, TC-046114, TC-046121, TC-046129, TC-046147, TC-046154, TC-046162, TC-046180, TC-046187, TC-046195, TC-046213, TC-046220, TC-046228, TC-046246, TC-046253, TC-046261, TC-046409, TC-046411–TC-046418, TC-046420 | TC-046002: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-046410 | TC-046410: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.11 ACS WIC EBT (`acs_wic_ebt`)

Authorizer code (Appendix C): 83 (WIC) · Card Types sent: 073 (542) · 372 test cases, 593 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-02 | eWIC BRs (Nevada, Kentucky, ACS WIC) send the EBT food stamp Card Type 073 instead of the eWIC Card Type 086 | High | 369 | TC-047446–TC-047872, TC-047877, TC-047879 | [TD-TC-047446.json](<../full_run Nov 30/acs_wic_ebt/test_data/TD-TC-047446.json>): `073` → `086 (eWIC)` |
| DF-05 | Totals Request uses the Card Label of another program | Medium | 24 | TC-047465, TC-047494, TC-047520, TC-047551, TC-047575, TC-047599, TC-047622, TC-047647, TC-047667, TC-047686, TC-047705, TC-047721, TC-047737, TC-047753, TC-047769, TC-047785, TC-047790, TC-047794, TC-047798, TC-047801, TC-047804, TC-047807, TC-047810, TC-047813 | [TD-TC-047465.step2.totals.json](<../full_run Nov 30/acs_wic_ebt/test_data/TD-TC-047465.step2.totals.json>): `EF` → `EWIC` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-047526–TC-047528, TC-047531, TC-047532 | [TD-TC-047526.json](<../full_run Nov 30/acs_wic_ebt/test_data/TD-TC-047526.json>): `expected approved` → `not supported for this card program (ATL105 10.5.5.1/10.5.5.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 36 | TC-047605–TC-047628, TC-047757–TC-047771, TC-047809, TC-047810 | [TD-TC-047605.json](<../full_run Nov 30/acs_wic_ebt/test_data/TD-TC-047605.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-047667, TC-047686, TC-047705, TC-047721, TC-047737, TC-047753, TC-047769, TC-047785 | [TD-TC-047667.step3.totals.json](<../full_run Nov 30/acs_wic_ebt/test_data/TD-TC-047667.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-047447, TC-047453, TC-047454, TC-047460, TC-047475, TC-047481, TC-047482, TC-047488, TC-047502, TC-047509, TC-047515, TC-047533, TC-047540, TC-047546, TC-047557, TC-047564, TC-047570, TC-047581, TC-047588, TC-047594, TC-047605, TC-047612, TC-047618, TC-047629, TC-047636, TC-047642, TC-047866, TC-047867, TC-047869–TC-047877, TC-047879 | TC-047447: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 45 | TC-047659–TC-047664, TC-047667, TC-047678–TC-047683, TC-047686, TC-047692, TC-047699–TC-047702, TC-047705, TC-047715–TC-047718, TC-047721, TC-047731–TC-047734, TC-047737, TC-047747–TC-047750, TC-047753, TC-047763–TC-047766, TC-047769, TC-047779–TC-047782, TC-047785 | [TD-TC-047659.step2.completion.json](<../full_run Nov 30/acs_wic_ebt/test_data/TD-TC-047659.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.12 Alliance Data Systems Proprietary (`alliance_data_systems_proprietary`)

Authorizer code (Appendix C): 92 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-049752–TC-049780, TC-049827–TC-049839, TC-049894–TC-049904, TC-049932–TC-049938, TC-049977–TC-049983, TC-050010, TC-050011, TC-050052 | [TD-TC-049752.json](<../full_run Nov 30/alliance_data_systems_proprietary/test_data/TD-TC-049752.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-049850, TC-049863, TC-049876, TC-049889, TC-049902, TC-049914, TC-049923, TC-049936 | [TD-TC-049850.step3.totals.json](<../full_run Nov 30/alliance_data_systems_proprietary/test_data/TD-TC-049850.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-050054 | [TD-TC-050054.json](<../full_run Nov 30/alliance_data_systems_proprietary/test_data/TD-TC-050054.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-049629, TC-049635, TC-049643, TC-049661, TC-049667, TC-049675, TC-049691, TC-049697, TC-049705, TC-049721, TC-049727, TC-049735, TC-049751, TC-049757, TC-049765, TC-049781, TC-049787, TC-049795, TC-050052–TC-050055 | TC-049629: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-049659, TC-050059, TC-050065 | [TD-TC-049659.json](<../full_run Nov 30/alliance_data_systems_proprietary/test_data/TD-TC-049659.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-049841, TC-049845–TC-049850, TC-049858–TC-049863, TC-049871–TC-049876, TC-049884–TC-049889, TC-049897–TC-049902, TC-049909–TC-049914, TC-049922, TC-049923, TC-049935, TC-049936 | [TD-TC-049841.step2.completion.json](<../full_run Nov 30/alliance_data_systems_proprietary/test_data/TD-TC-049841.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; no ADS code in Appendix E - 056 Generic proprietary?.

### A.13 American Express Credit (`american_express_credit`)

Authorizer code (Appendix C): 01 · Card Types sent: 020 (1326) · 811 test cases, 1,404 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 10 | TC-011983, TC-012006, TC-012029, TC-012049, TC-012069, TC-012089, TC-012109, TC-012129, TC-012143, TC-012170 | [TD-TC-011983.step3.totals.json](<../full_run Nov 30/american_express_credit/test_data/TD-TC-011983.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 5 | TC-012458–TC-012460, TC-012463, TC-012464 | [TD-TC-012458.json](<../full_run Nov 30/american_express_credit/test_data/TD-TC-012458.json>): `0330` → `A value that meets: AN, variable length 51.` |
| DF-13 | Approved Purchase / Authorization Only step accepts several Response Codes | Low | 7 | TC-012147–TC-012153 | TC-012147: `any of 0, 1, 2` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 88 | TC-011614, TC-011620, TC-011621, TC-011638, TC-011639, TC-011643, TC-011657, TC-011663, TC-011664, TC-011682, TC-011683, TC-011687, TC-011699, TC-011706, TC-011723, TC-011724, TC-011728, TC-011738, TC-011745, TC-011762, TC-011763, TC-011767, TC-011776, TC-011783, TC-011800, TC-011801, TC-011805, TC-011815, TC-011822, TC-011839, TC-011840, TC-011844, TC-011854, TC-011861, TC-011872, TC-011873, TC-011879, TC-011880, TC-011884, TC-011897, TC-011904, TC-011921, TC-011922, TC-011926, TC-011976, TC-011977, TC-011999, TC-012000, TC-012024, TC-012025, TC-012044, TC-012045, TC-012064, TC-012065, TC-012084, TC-012085, TC-012104, TC-012105, TC-012124, TC-012125, TC-012373, TC-012374, TC-012385, TC-012386, TC-012399, TC-012400, TC-012409, TC-012410, TC-012419, TC-012420, TC-012424, TC-012430, TC-012447–TC-012449, TC-012451–TC-012464 | TC-011614: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 82 | TC-011971–TC-011975, TC-011978, TC-011979, TC-011983, TC-011994–TC-011998, TC-012001, TC-012002, TC-012006, TC-012012, TC-012019–TC-012023, TC-012029, TC-012039–TC-012043, TC-012049, TC-012059–TC-012063, TC-012069, TC-012079–TC-012083, TC-012089, TC-012099–TC-012103, TC-012109, TC-012119–TC-012123, TC-012129, TC-012139, TC-012143, TC-012166, TC-012170, TC-012369–TC-012372, TC-012375, TC-012376, TC-012381–TC-012384, TC-012387, TC-012388, TC-012392, TC-012395–TC-012398, TC-012405–TC-012408, TC-012415–TC-012418 | [TD-TC-011971.step2.completion.json](<../full_run Nov 30/american_express_credit/test_data/TD-TC-011971.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.14 Bank of America Direct Debit (`bank_of_america_direct_debit`)

Authorizer code (Appendix C): 43 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-030724, TC-030736, TC-030737, TC-030739, TC-030763, TC-030798, TC-030833 | [TD-TC-030724.step3.timeout-reversal.json](<../full_run Nov 30/bank_of_america_direct_debit/test_data/TD-TC-030724.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-030729, TC-030768, TC-030803, TC-030838 | [TD-TC-030729.step3.totals.json](<../full_run Nov 30/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-030933 | [TD-TC-030933.json](<../full_run Nov 30/bank_of_america_direct_debit/test_data/TD-TC-030933.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-030701, TC-030709, TC-030719, TC-030740, TC-030748, TC-030758, TC-030775, TC-030783, TC-030793, TC-030810, TC-030818, TC-030828, TC-030932–TC-030938 | TC-030701: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-030635, TC-030638–TC-030640, TC-030653, TC-030656–TC-030658, TC-030671, TC-030674–TC-030676, TC-030689, TC-030692–TC-030694, TC-030699, TC-030700, TC-030721–TC-030726, TC-030728, TC-030729, TC-030760–TC-030765, TC-030767, TC-030768, TC-030795–TC-030800, TC-030802, TC-030803, TC-030830–TC-030835, TC-030837, TC-030838 | [TD-TC-030635.step2.timeout-reversal.json](<../full_run Nov 30/bank_of_america_direct_debit/test_data/TD-TC-030635.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.15 Bank of America Direct PINless POS Debit (`bank_of_america_direct_pinless_debit`)

Authorizer code (Appendix C): 43 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-030939–TC-031244 | [TD-TC-030939.json](<../full_run Nov 30/bank_of_america_direct_pinless_debit/test_data/TD-TC-030939.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-031030–TC-031032, TC-031034, TC-031036, TC-031038 | [TD-TC-031030.json](<../full_run Nov 30/bank_of_america_direct_pinless_debit/test_data/TD-TC-031030.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-031123–TC-031150, TC-031199–TC-031201 | [TD-TC-031123.json](<../full_run Nov 30/bank_of_america_direct_pinless_debit/test_data/TD-TC-031123.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-031067–TC-031121, TC-031193–TC-031198, TC-031209, TC-031210, TC-031218, TC-031219, TC-031225, TC-031226, TC-031232, TC-031233 | [TD-TC-031067.json](<../full_run Nov 30/bank_of_america_direct_pinless_debit/test_data/TD-TC-031067.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-030951, TC-030952, TC-030956–TC-030961, TC-030983, TC-030984, TC-030989–TC-030994, TC-031013, TC-031014, TC-031018–TC-031023, TC-031050, TC-031051, TC-031055–TC-031060, TC-031078, TC-031079, TC-031083–TC-031088, TC-031106, TC-031107, TC-031111–TC-031116, TC-031134, TC-031135, TC-031138–TC-031143, TC-031162, TC-031163, TC-031167–TC-031172 | [TD-TC-030951.step2.timeout-reversal.json](<../full_run Nov 30/bank_of_america_direct_pinless_debit/test_data/TD-TC-030951.step2.timeout-reversal.json>): `0932` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-030951, TC-030952, TC-030956–TC-030962, TC-030983, TC-030984, TC-030989–TC-030995, TC-031013, TC-031014, TC-031018–TC-031024, TC-031050, TC-031051, TC-031055–TC-031061, TC-031162, TC-031163, TC-031167–TC-031173, TC-031180, TC-031184, TC-031188, TC-031191, TC-031203, TC-031235–TC-031241 | [TD-TC-030951.step1.purchase.json](<../full_run Nov 30/bank_of_america_direct_pinless_debit/test_data/TD-TC-030951.step1.purchase.json>): `0932` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-030940, TC-030946, TC-030947, TC-030953, TC-030972, TC-030978, TC-030979, TC-030985, TC-031002, TC-031009, TC-031015, TC-031039, TC-031046, TC-031052, TC-031067, TC-031074, TC-031080, TC-031095, TC-031102, TC-031108, TC-031123, TC-031130, TC-031136, TC-031151, TC-031158, TC-031164, TC-031235–TC-031241, TC-031244 | TC-030940: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-030956, TC-030959–TC-030961, TC-030989, TC-030992–TC-030994, TC-031018, TC-031021–TC-031023, TC-031036, TC-031055, TC-031058–TC-031060, TC-031083, TC-031086–TC-031088, TC-031111, TC-031114–TC-031116, TC-031138, TC-031141–TC-031143, TC-031167, TC-031170–TC-031172 | [TD-TC-030956.step2.timeout-reversal.json](<../full_run Nov 30/bank_of_america_direct_pinless_debit/test_data/TD-TC-030956.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.16 Bank of America PayPoint Debit (`bank_of_america_paypoint_debit`)

Authorizer code (Appendix C): 41 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-029486, TC-029498, TC-029499, TC-029501, TC-029525, TC-029560, TC-029595 | [TD-TC-029486.step3.timeout-reversal.json](<../full_run Nov 30/bank_of_america_paypoint_debit/test_data/TD-TC-029486.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-029491, TC-029530, TC-029565, TC-029600 | [TD-TC-029491.step3.totals.json](<../full_run Nov 30/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-029695 | [TD-TC-029695.json](<../full_run Nov 30/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-029463, TC-029471, TC-029481, TC-029502, TC-029510, TC-029520, TC-029537, TC-029545, TC-029555, TC-029572, TC-029580, TC-029590, TC-029694–TC-029700 | TC-029463: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-029397, TC-029400–TC-029402, TC-029415, TC-029418–TC-029420, TC-029433, TC-029436–TC-029438, TC-029451, TC-029454–TC-029456, TC-029461, TC-029462, TC-029483–TC-029488, TC-029490, TC-029491, TC-029522–TC-029527, TC-029529, TC-029530, TC-029557–TC-029562, TC-029564, TC-029565, TC-029592–TC-029597, TC-029599, TC-029600 | [TD-TC-029397.step2.timeout-reversal.json](<../full_run Nov 30/bank_of_america_paypoint_debit/test_data/TD-TC-029397.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.17 Bank of America PayPoint PINless POS Debit (`bank_of_america_paypoint_pinless_debit`)

Authorizer code (Appendix C): 41 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-029701–TC-030006 | [TD-TC-029701.json](<../full_run Nov 30/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029701.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-029792–TC-029794, TC-029796, TC-029798, TC-029800 | [TD-TC-029792.json](<../full_run Nov 30/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029792.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-029885–TC-029912, TC-029961–TC-029963 | [TD-TC-029885.json](<../full_run Nov 30/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029885.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-029829–TC-029883, TC-029955–TC-029960, TC-029971, TC-029972, TC-029980, TC-029981, TC-029987, TC-029988, TC-029994, TC-029995 | [TD-TC-029829.json](<../full_run Nov 30/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029829.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-029713, TC-029714, TC-029718–TC-029723, TC-029745, TC-029746, TC-029751–TC-029756, TC-029775, TC-029776, TC-029780–TC-029785, TC-029812, TC-029813, TC-029817–TC-029822, TC-029840, TC-029841, TC-029845–TC-029850, TC-029868, TC-029869, TC-029873–TC-029878, TC-029896, TC-029897, TC-029900–TC-029905, TC-029924, TC-029925, TC-029929–TC-029934 | [TD-TC-029713.step2.timeout-reversal.json](<../full_run Nov 30/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029713.step2.timeout-reversal.json>): `0930` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-029713, TC-029714, TC-029718–TC-029724, TC-029745, TC-029746, TC-029751–TC-029757, TC-029775, TC-029776, TC-029780–TC-029786, TC-029812, TC-029813, TC-029817–TC-029823, TC-029924, TC-029925, TC-029929–TC-029935, TC-029942, TC-029946, TC-029950, TC-029953, TC-029965, TC-029997–TC-030003 | [TD-TC-029713.step1.purchase.json](<../full_run Nov 30/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029713.step1.purchase.json>): `0930` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-029702, TC-029708, TC-029709, TC-029715, TC-029734, TC-029740, TC-029741, TC-029747, TC-029764, TC-029771, TC-029777, TC-029801, TC-029808, TC-029814, TC-029829, TC-029836, TC-029842, TC-029857, TC-029864, TC-029870, TC-029885, TC-029892, TC-029898, TC-029913, TC-029920, TC-029926, TC-029997–TC-030003, TC-030006 | TC-029702: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-029718, TC-029721–TC-029723, TC-029751, TC-029754–TC-029756, TC-029780, TC-029783–TC-029785, TC-029798, TC-029817, TC-029820–TC-029822, TC-029845, TC-029848–TC-029850, TC-029873, TC-029876–TC-029878, TC-029900, TC-029903–TC-029905, TC-029929, TC-029932–TC-029934 | [TD-TC-029718.step2.timeout-reversal.json](<../full_run Nov 30/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029718.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.18 Bank of America/Deluxe EBT (`bank_of_america_deluxe_ebt`)

Authorizer code (Appendix C): 52 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-035273–TC-035275, TC-035277, TC-035278 | [TD-TC-035273.json](<../full_run Nov 30/bank_of_america_deluxe_ebt/test_data/TD-TC-035273.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-035378–TC-035410, TC-035495–TC-035501, TC-035531, TC-035532 | [TD-TC-035378.json](<../full_run Nov 30/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-035167, TC-035173, TC-035174, TC-035182, TC-035204, TC-035210, TC-035211, TC-035219, TC-035240, TC-035247, TC-035255, TC-035279, TC-035286, TC-035294, TC-035312, TC-035319, TC-035327, TC-035345, TC-035352, TC-035360, TC-035378, TC-035385, TC-035393, TC-035411, TC-035418, TC-035426, TC-035574, TC-035576–TC-035583, TC-035585 | TC-035167: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-035575 | TC-035575: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.19 BUYCheck Check (`buycheck_check`)

Authorizer code (Appendix C): 80 · Card Types sent: 041 (173) · 177 test cases, 185 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 8 | TC-046486–TC-046489, TC-046491, TC-046493, TC-046494, TC-046496 | [TD-TC-046486.json](<../full_run Nov 30/buycheck_check/test_data/TD-TC-046486.json>): `expected approved` → `not supported for this card program (ATL105 10.8.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 15 | TC-046558–TC-046577 | [TD-TC-046558.json](<../full_run Nov 30/buycheck_check/test_data/TD-TC-046558.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-046422, TC-046428, TC-046429, TC-046433, TC-046445, TC-046451, TC-046452, TC-046456, TC-046466, TC-046473, TC-046477, TC-046497, TC-046504, TC-046508, TC-046517, TC-046524, TC-046529, TC-046531, TC-046538, TC-046545, TC-046549, TC-046558, TC-046565, TC-046569, TC-046578, TC-046585, TC-046589, TC-046622–TC-046633, TC-046635 | TC-046422: `stored credential POS Entry Mode value of '10'` |

Card Type to confirm: 041 (Certegy) sent; no BUYCheck code in Appendix E - 045 Generic check?.

### A.20 BUYPASS Fleet (`buypass_fleet`)

Authorizer code (Appendix C): - · Card Types sent: 001 (583) · 380 test cases, 621 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 49 | TC-017487–TC-017518, TC-017605–TC-017616, TC-017667–TC-017674, TC-017742 | [TD-TC-017487.json](<../full_run Nov 30/buypass_fleet/test_data/TD-TC-017487.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-017561, TC-017574, TC-017587, TC-017600, TC-017613, TC-017625 | [TD-TC-017561.step3.totals.json](<../full_run Nov 30/buypass_fleet/test_data/TD-TC-017561.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-017732, TC-017738 | [TD-TC-017732.json](<../full_run Nov 30/buypass_fleet/test_data/TD-TC-017732.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 40 | TC-017348, TC-017355, TC-017364, TC-017387, TC-017394, TC-017395, TC-017403, TC-017420, TC-017427, TC-017428, TC-017436, TC-017453, TC-017460, TC-017461, TC-017469, TC-017486, TC-017493, TC-017494, TC-017502, TC-017519, TC-017526, TC-017527, TC-017535, TC-017726–TC-017742 | TC-017348: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-017384, TC-017746, TC-017756 | [TD-TC-017384.json](<../full_run Nov 30/buypass_fleet/test_data/TD-TC-017384.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-017552, TC-017556–TC-017561, TC-017569–TC-017574, TC-017582–TC-017587, TC-017595–TC-017600, TC-017608–TC-017613, TC-017620–TC-017625 | [TD-TC-017552.step2.completion.json](<../full_run Nov 30/buypass_fleet/test_data/TD-TC-017552.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.21 Car Care Proprietary (`car_care_proprietary`)

Authorizer code (Appendix C): 39 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | 371 | TC-028140–TC-028565, TC-028570–TC-028581 | [TD-TC-028140.step1.purchase.json](<../full_run Nov 30/car_care_proprietary/test_data/TD-TC-028140.step1.purchase.json>): `050` → `061 (Car Care One)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-028264–TC-028292, TC-028339–TC-028351, TC-028406–TC-028416, TC-028444–TC-028450, TC-028489–TC-028495, TC-028522, TC-028523, TC-028564 | [TD-TC-028264.json](<../full_run Nov 30/car_care_proprietary/test_data/TD-TC-028264.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-028362, TC-028375, TC-028388, TC-028401, TC-028414, TC-028426, TC-028435, TC-028448 | [TD-TC-028362.step3.totals.json](<../full_run Nov 30/car_care_proprietary/test_data/TD-TC-028362.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-028566 | [TD-TC-028566.json](<../full_run Nov 30/car_care_proprietary/test_data/TD-TC-028566.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-028141, TC-028147, TC-028155, TC-028173, TC-028179, TC-028187, TC-028203, TC-028209, TC-028217, TC-028233, TC-028239, TC-028247, TC-028263, TC-028269, TC-028277, TC-028293, TC-028299, TC-028307, TC-028564–TC-028567 | TC-028141: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-028171, TC-028571, TC-028577 | [TD-TC-028171.json](<../full_run Nov 30/car_care_proprietary/test_data/TD-TC-028171.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-028353, TC-028357–TC-028362, TC-028370–TC-028375, TC-028383–TC-028388, TC-028396–TC-028401, TC-028409–TC-028414, TC-028421–TC-028426, TC-028434, TC-028435, TC-028447, TC-028448 | [TD-TC-028353.step2.completion.json](<../full_run Nov 30/car_care_proprietary/test_data/TD-TC-028353.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.22 Cardlock (BP PayPoint) Fleet (`cardlock_bp_paypoint_fleet`)

Authorizer code (Appendix C): 30 · Card Types sent: 001 (581) · 378 test cases, 619 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 49 | TC-023908–TC-023939, TC-024026–TC-024037, TC-024088–TC-024095, TC-024163 | [TD-TC-023908.json](<../full_run Nov 30/cardlock_bp_paypoint_fleet/test_data/TD-TC-023908.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-023982, TC-023995, TC-024008, TC-024021, TC-024034, TC-024046 | [TD-TC-023982.step3.totals.json](<../full_run Nov 30/cardlock_bp_paypoint_fleet/test_data/TD-TC-023982.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-024153, TC-024159 | [TD-TC-024153.json](<../full_run Nov 30/cardlock_bp_paypoint_fleet/test_data/TD-TC-024153.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 35 | TC-023769, TC-023776, TC-023785, TC-023808, TC-023815, TC-023824, TC-023841, TC-023848, TC-023857, TC-023874, TC-023881, TC-023890, TC-023907, TC-023914, TC-023923, TC-023940, TC-023947, TC-023956, TC-024147–TC-024163 | TC-023769: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-023805, TC-024167, TC-024176 | [TD-TC-023805.json](<../full_run Nov 30/cardlock_bp_paypoint_fleet/test_data/TD-TC-023805.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-023973, TC-023977–TC-023982, TC-023990–TC-023995, TC-024003–TC-024008, TC-024016–TC-024021, TC-024029–TC-024034, TC-024041–TC-024046 | [TD-TC-023973.step2.completion.json](<../full_run Nov 30/cardlock_bp_paypoint_fleet/test_data/TD-TC-023973.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 001 (BUYPASS fleet) sent; Appendix E has 083 Cardlock Fuel System, Inc. fleet - confirm it is this program.

### A.23 Certegy Check (`certegy_check`)

Authorizer code (Appendix C): 08 · Card Types sent: 041 (173) · 177 test cases, 185 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 8 | TC-016454–TC-016457, TC-016459, TC-016461, TC-016462, TC-016464 | [TD-TC-016454.json](<../full_run Nov 30/certegy_check/test_data/TD-TC-016454.json>): `expected approved` → `not supported for this card program (ATL105 10.8.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 15 | TC-016526–TC-016545 | [TD-TC-016526.json](<../full_run Nov 30/certegy_check/test_data/TD-TC-016526.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-016390, TC-016396, TC-016397, TC-016401, TC-016413, TC-016419, TC-016420, TC-016424, TC-016434, TC-016441, TC-016445, TC-016465, TC-016472, TC-016476, TC-016485, TC-016492, TC-016497, TC-016499, TC-016506, TC-016513, TC-016517, TC-016526, TC-016533, TC-016537, TC-016546, TC-016553, TC-016557, TC-016590–TC-016601, TC-016603 | TC-016390: `stored credential POS Entry Mode value of '10'` |

### A.24 Citi Proprietary (`citi_proprietary`)

Authorizer code (Appendix C): 32 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-024720–TC-024748, TC-024795–TC-024807, TC-024862–TC-024872, TC-024900–TC-024906, TC-024945–TC-024951, TC-024978, TC-024979, TC-025020 | [TD-TC-024720.json](<../full_run Nov 30/citi_proprietary/test_data/TD-TC-024720.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-024818, TC-024831, TC-024844, TC-024857, TC-024870, TC-024882, TC-024891, TC-024904 | [TD-TC-024818.step3.totals.json](<../full_run Nov 30/citi_proprietary/test_data/TD-TC-024818.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-025022 | [TD-TC-025022.json](<../full_run Nov 30/citi_proprietary/test_data/TD-TC-025022.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-024597, TC-024603, TC-024611, TC-024629, TC-024635, TC-024643, TC-024659, TC-024665, TC-024673, TC-024689, TC-024695, TC-024703, TC-024719, TC-024725, TC-024733, TC-024749, TC-024755, TC-024763, TC-025020–TC-025023 | TC-024597: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-024627, TC-025027, TC-025033 | [TD-TC-024627.json](<../full_run Nov 30/citi_proprietary/test_data/TD-TC-024627.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-024809, TC-024813–TC-024818, TC-024826–TC-024831, TC-024839–TC-024844, TC-024852–TC-024857, TC-024865–TC-024870, TC-024877–TC-024882, TC-024890, TC-024891, TC-024903, TC-024904 | [TD-TC-024809.step2.completion.json](<../full_run Nov 30/citi_proprietary/test_data/TD-TC-024809.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; no Citi code in Appendix E - 056 Generic proprietary?.

### A.25 Comdata Corporation Proprietary (`comdata_corporation_proprietary`)

Authorizer code (Appendix C): 87 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-048476–TC-048504, TC-048551–TC-048563, TC-048618–TC-048628, TC-048656–TC-048662, TC-048701–TC-048707, TC-048734, TC-048735, TC-048776 | [TD-TC-048476.json](<../full_run Nov 30/comdata_corporation_proprietary/test_data/TD-TC-048476.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-048574, TC-048587, TC-048600, TC-048613, TC-048626, TC-048638, TC-048647, TC-048660 | [TD-TC-048574.step3.totals.json](<../full_run Nov 30/comdata_corporation_proprietary/test_data/TD-TC-048574.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-048778 | [TD-TC-048778.json](<../full_run Nov 30/comdata_corporation_proprietary/test_data/TD-TC-048778.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-048353, TC-048359, TC-048367, TC-048385, TC-048391, TC-048399, TC-048415, TC-048421, TC-048429, TC-048445, TC-048451, TC-048459, TC-048475, TC-048481, TC-048489, TC-048505, TC-048511, TC-048519, TC-048776–TC-048779 | TC-048353: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-048383, TC-048783, TC-048789 | [TD-TC-048383.json](<../full_run Nov 30/comdata_corporation_proprietary/test_data/TD-TC-048383.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-048565, TC-048569–TC-048574, TC-048582–TC-048587, TC-048595–TC-048600, TC-048608–TC-048613, TC-048621–TC-048626, TC-048633–TC-048638, TC-048646, TC-048647, TC-048659, TC-048660 | [TD-TC-048565.step2.completion.json](<../full_run Nov 30/comdata_corporation_proprietary/test_data/TD-TC-048565.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; Appendix E lists COMDATA codes 094-096 only for Table Load - confirm.

### A.26 COMDATA Fleet Fleet (`comdata_fleet_fleet`)

Authorizer code (Appendix C): 33 · Card Types sent: 001 (572) · 368 test cases, 609 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 51 | TC-025182–TC-025214, TC-025323–TC-025339, TC-025374–TC-025376, TC-025421, TC-025423, TC-025430 | [TD-TC-025182.json](<../full_run Nov 30/comdata_fleet_fleet/test_data/TD-TC-025182.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-025264, TC-025282, TC-025300, TC-025318, TC-025336, TC-025353 | [TD-TC-025264.step3.totals.json](<../full_run Nov 30/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-025419, TC-025425 | [TD-TC-025419.json](<../full_run Nov 30/comdata_fleet_fleet/test_data/TD-TC-025419.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-025039, TC-025046, TC-025055, TC-025079, TC-025086, TC-025095, TC-025113, TC-025120, TC-025129, TC-025147, TC-025154, TC-025163, TC-025181, TC-025188, TC-025197, TC-025215, TC-025222, TC-025231, TC-025417–TC-025430 | TC-025039: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-025250, TC-025257–TC-025261, TC-025264, TC-025275–TC-025279, TC-025282, TC-025293–TC-025297, TC-025300, TC-025311–TC-025315, TC-025318, TC-025329–TC-025333, TC-025336, TC-025346–TC-025350, TC-025353 | [TD-TC-025250.step2.completion.json](<../full_run Nov 30/comdata_fleet_fleet/test_data/TD-TC-025250.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 001 (BUYPASS fleet) sent; Appendix E lists 094 COMDATA Card (Table Load list only) - confirm.

### A.27 ConnectPay Debit (`connectpay_debit`)

Authorizer code (Appendix C): 44 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-031343, TC-031355, TC-031356, TC-031358, TC-031382, TC-031417, TC-031452 | [TD-TC-031343.step3.timeout-reversal.json](<../full_run Nov 30/connectpay_debit/test_data/TD-TC-031343.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-031348, TC-031387, TC-031422, TC-031457 | [TD-TC-031348.step3.totals.json](<../full_run Nov 30/connectpay_debit/test_data/TD-TC-031348.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-031552 | [TD-TC-031552.json](<../full_run Nov 30/connectpay_debit/test_data/TD-TC-031552.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-031320, TC-031328, TC-031338, TC-031359, TC-031367, TC-031377, TC-031394, TC-031402, TC-031412, TC-031429, TC-031437, TC-031447, TC-031551–TC-031557 | TC-031320: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-031254, TC-031257–TC-031259, TC-031272, TC-031275–TC-031277, TC-031290, TC-031293–TC-031295, TC-031308, TC-031311–TC-031313, TC-031318, TC-031319, TC-031340–TC-031345, TC-031347, TC-031348, TC-031379–TC-031384, TC-031386, TC-031387, TC-031414–TC-031419, TC-031421, TC-031422, TC-031449–TC-031454, TC-031456, TC-031457 | [TD-TC-031254.step2.timeout-reversal.json](<../full_run Nov 30/connectpay_debit/test_data/TD-TC-031254.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.28 ConnectPay PINless POS Debit (`connectpay_pinless_debit`)

Authorizer code (Appendix C): 44 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-031558–TC-031863 | [TD-TC-031558.json](<../full_run Nov 30/connectpay_pinless_debit/test_data/TD-TC-031558.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-031649–TC-031651, TC-031653, TC-031655, TC-031657 | [TD-TC-031649.json](<../full_run Nov 30/connectpay_pinless_debit/test_data/TD-TC-031649.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-031742–TC-031769, TC-031818–TC-031820 | [TD-TC-031742.json](<../full_run Nov 30/connectpay_pinless_debit/test_data/TD-TC-031742.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-031686–TC-031740, TC-031812–TC-031817, TC-031828, TC-031829, TC-031837, TC-031838, TC-031844, TC-031845, TC-031851, TC-031852 | [TD-TC-031686.json](<../full_run Nov 30/connectpay_pinless_debit/test_data/TD-TC-031686.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-031570, TC-031571, TC-031575–TC-031580, TC-031602, TC-031603, TC-031608–TC-031613, TC-031632, TC-031633, TC-031637–TC-031642, TC-031669, TC-031670, TC-031674–TC-031679, TC-031697, TC-031698, TC-031702–TC-031707, TC-031725, TC-031726, TC-031730–TC-031735, TC-031753, TC-031754, TC-031757–TC-031762, TC-031781, TC-031782, TC-031786–TC-031791 | [TD-TC-031570.step2.timeout-reversal.json](<../full_run Nov 30/connectpay_pinless_debit/test_data/TD-TC-031570.step2.timeout-reversal.json>): `0530` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-031570, TC-031571, TC-031575–TC-031581, TC-031602, TC-031603, TC-031608–TC-031614, TC-031632, TC-031633, TC-031637–TC-031643, TC-031669, TC-031670, TC-031674–TC-031680, TC-031781, TC-031782, TC-031786–TC-031792, TC-031799, TC-031803, TC-031807, TC-031810, TC-031822, TC-031854–TC-031860 | [TD-TC-031570.step1.purchase.json](<../full_run Nov 30/connectpay_pinless_debit/test_data/TD-TC-031570.step1.purchase.json>): `0530` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-031559, TC-031565, TC-031566, TC-031572, TC-031591, TC-031597, TC-031598, TC-031604, TC-031621, TC-031628, TC-031634, TC-031658, TC-031665, TC-031671, TC-031686, TC-031693, TC-031699, TC-031714, TC-031721, TC-031727, TC-031742, TC-031749, TC-031755, TC-031770, TC-031777, TC-031783, TC-031854–TC-031860, TC-031863 | TC-031559: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-031575, TC-031578–TC-031580, TC-031608, TC-031611–TC-031613, TC-031637, TC-031640–TC-031642, TC-031655, TC-031674, TC-031677–TC-031679, TC-031702, TC-031705–TC-031707, TC-031730, TC-031733–TC-031735, TC-031757, TC-031760–TC-031762, TC-031786, TC-031789–TC-031791 | [TD-TC-031575.step2.timeout-reversal.json](<../full_run Nov 30/connectpay_pinless_debit/test_data/TD-TC-031575.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.29 Credit Union 24-FID Debit (`credit_union_24_fid_debit`)

Authorizer code (Appendix C): 68 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-042567, TC-042579, TC-042580, TC-042582, TC-042606, TC-042641, TC-042676 | [TD-TC-042567.step3.timeout-reversal.json](<../full_run Nov 30/credit_union_24_fid_debit/test_data/TD-TC-042567.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-042572, TC-042611, TC-042646, TC-042681 | [TD-TC-042572.step3.totals.json](<../full_run Nov 30/credit_union_24_fid_debit/test_data/TD-TC-042572.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-042776 | [TD-TC-042776.json](<../full_run Nov 30/credit_union_24_fid_debit/test_data/TD-TC-042776.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-042544, TC-042552, TC-042562, TC-042583, TC-042591, TC-042601, TC-042618, TC-042626, TC-042636, TC-042653, TC-042661, TC-042671, TC-042775–TC-042781 | TC-042544: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-042478, TC-042481–TC-042483, TC-042496, TC-042499–TC-042501, TC-042514, TC-042517–TC-042519, TC-042532, TC-042535–TC-042537, TC-042542, TC-042543, TC-042564–TC-042569, TC-042571, TC-042572, TC-042603–TC-042608, TC-042610, TC-042611, TC-042638–TC-042643, TC-042645, TC-042646, TC-042673–TC-042678, TC-042680, TC-042681 | [TD-TC-042478.step2.timeout-reversal.json](<../full_run Nov 30/credit_union_24_fid_debit/test_data/TD-TC-042478.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.30 Credit Union 24-FID PINless POS Debit (`credit_union_24_fid_pinless_debit`)

Authorizer code (Appendix C): 68 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-042782–TC-043087 | [TD-TC-042782.json](<../full_run Nov 30/credit_union_24_fid_pinless_debit/test_data/TD-TC-042782.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-042873–TC-042875, TC-042877, TC-042879, TC-042881 | [TD-TC-042873.json](<../full_run Nov 30/credit_union_24_fid_pinless_debit/test_data/TD-TC-042873.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-042966–TC-042993, TC-043042–TC-043044 | [TD-TC-042966.json](<../full_run Nov 30/credit_union_24_fid_pinless_debit/test_data/TD-TC-042966.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-042910–TC-042964, TC-043036–TC-043041, TC-043052, TC-043053, TC-043061, TC-043062, TC-043068, TC-043069, TC-043075, TC-043076 | [TD-TC-042910.json](<../full_run Nov 30/credit_union_24_fid_pinless_debit/test_data/TD-TC-042910.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-042794, TC-042795, TC-042799–TC-042804, TC-042826, TC-042827, TC-042832–TC-042837, TC-042856, TC-042857, TC-042861–TC-042866, TC-042893, TC-042894, TC-042898–TC-042903, TC-042921, TC-042922, TC-042926–TC-042931, TC-042949, TC-042950, TC-042954–TC-042959, TC-042977, TC-042978, TC-042981–TC-042986, TC-043005, TC-043006, TC-043010–TC-043015 | [TD-TC-042794.step2.timeout-reversal.json](<../full_run Nov 30/credit_union_24_fid_pinless_debit/test_data/TD-TC-042794.step2.timeout-reversal.json>): `0629` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-042794, TC-042795, TC-042799–TC-042805, TC-042826, TC-042827, TC-042832–TC-042838, TC-042856, TC-042857, TC-042861–TC-042867, TC-042893, TC-042894, TC-042898–TC-042904, TC-043005, TC-043006, TC-043010–TC-043016, TC-043023, TC-043027, TC-043031, TC-043034, TC-043046, TC-043078–TC-043084 | [TD-TC-042794.step1.purchase.json](<../full_run Nov 30/credit_union_24_fid_pinless_debit/test_data/TD-TC-042794.step1.purchase.json>): `0629` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-042783, TC-042789, TC-042790, TC-042796, TC-042815, TC-042821, TC-042822, TC-042828, TC-042845, TC-042852, TC-042858, TC-042882, TC-042889, TC-042895, TC-042910, TC-042917, TC-042923, TC-042938, TC-042945, TC-042951, TC-042966, TC-042973, TC-042979, TC-042994, TC-043001, TC-043007, TC-043078–TC-043084, TC-043087 | TC-042783: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-042799, TC-042802–TC-042804, TC-042832, TC-042835–TC-042837, TC-042861, TC-042864–TC-042866, TC-042879, TC-042898, TC-042901–TC-042903, TC-042926, TC-042929–TC-042931, TC-042954, TC-042957–TC-042959, TC-042981, TC-042984–TC-042986, TC-043010, TC-043013–TC-043015 | [TD-TC-042799.step2.timeout-reversal.json](<../full_run Nov 30/credit_union_24_fid_pinless_debit/test_data/TD-TC-042799.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.31 Deluxe EBT (`deluxe_ebt`)

Authorizer code (Appendix C): 60 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-039017–TC-039019, TC-039021, TC-039022 | [TD-TC-039017.json](<../full_run Nov 30/deluxe_ebt/test_data/TD-TC-039017.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-039122–TC-039154, TC-039239–TC-039245, TC-039275, TC-039276 | [TD-TC-039122.json](<../full_run Nov 30/deluxe_ebt/test_data/TD-TC-039122.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-038911, TC-038917, TC-038918, TC-038926, TC-038948, TC-038954, TC-038955, TC-038963, TC-038984, TC-038991, TC-038999, TC-039023, TC-039030, TC-039038, TC-039056, TC-039063, TC-039071, TC-039089, TC-039096, TC-039104, TC-039122, TC-039129, TC-039137, TC-039155, TC-039162, TC-039170, TC-039318, TC-039320–TC-039327, TC-039329 | TC-038911: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-039319 | TC-039319: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.32 Discover Network Credit (`discover_network_credit`)

Authorizer code (Appendix C): 04 · Card Types sent: 020 (1335) · 820 test cases, 1,413 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 10 | TC-011127, TC-011150, TC-011173, TC-011193, TC-011213, TC-011233, TC-011253, TC-011273, TC-011287, TC-011317 | [TD-TC-011127.step3.totals.json](<../full_run Nov 30/discover_network_credit/test_data/TD-TC-011127.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 7 | TC-011596, TC-011597, TC-011606–TC-011608, TC-011611, TC-011612 | [TD-TC-011596.json](<../full_run Nov 30/discover_network_credit/test_data/TD-TC-011596.json>): `0927` → `A value that meets: AN, variable length 51.` |
| DF-13 | Approved Purchase / Authorization Only step accepts several Response Codes | Low | 10 | TC-011291–TC-011300 | TC-011291: `any of 0, 1, 2` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 100 | TC-010760, TC-010766, TC-010767, TC-010782, TC-010783, TC-010787, TC-010803, TC-010809, TC-010810, TC-010826, TC-010827, TC-010831, TC-010845, TC-010852, TC-010868, TC-010869, TC-010873, TC-010885, TC-010892, TC-010907, TC-010908, TC-010912, TC-010923, TC-010930, TC-010946, TC-010947, TC-010951, TC-010963, TC-010970, TC-010985, TC-010986, TC-010990, TC-011002, TC-011009, TC-011019, TC-011020, TC-011026, TC-011027, TC-011031, TC-011042, TC-011049, TC-011064, TC-011065, TC-011069, TC-011120, TC-011121, TC-011143, TC-011144, TC-011168, TC-011169, TC-011188, TC-011189, TC-011208, TC-011209, TC-011228, TC-011229, TC-011248, TC-011249, TC-011268, TC-011269, TC-011291–TC-011300, TC-011519, TC-011520, TC-011531, TC-011532, TC-011545, TC-011546, TC-011555, TC-011556, TC-011565, TC-011566, TC-011570, TC-011576, TC-011593–TC-011612 | TC-010760: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 82 | TC-011115–TC-011119, TC-011122, TC-011123, TC-011127, TC-011138–TC-011142, TC-011145, TC-011146, TC-011150, TC-011156, TC-011163–TC-011167, TC-011173, TC-011183–TC-011187, TC-011193, TC-011203–TC-011207, TC-011213, TC-011223–TC-011227, TC-011233, TC-011243–TC-011247, TC-011253, TC-011263–TC-011267, TC-011273, TC-011283, TC-011287, TC-011313, TC-011317, TC-011515–TC-011518, TC-011521, TC-011522, TC-011527–TC-011530, TC-011533, TC-011534, TC-011538, TC-011541–TC-011544, TC-011551–TC-011554, TC-011561–TC-011564 | [TD-TC-011115.step2.completion.json](<../full_run Nov 30/discover_network_credit/test_data/TD-TC-011115.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.33 ECA/ TeleCheck Service Check (`eca_telecheck_service_check`)

Authorizer code (Appendix C): 09 · Card Types sent: 041 (177) · 178 test cases, 186 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | 177 | TC-016604–TC-016812, TC-016816 | [TD-TC-016604.json](<../full_run Nov 30/eca_telecheck_service_check/test_data/TD-TC-016604.json>): `041` → `046 (ECA/ TeleCheck Service)` |
| DF-05 | Totals Request uses the Card Label of another program | Medium | 8 | TC-016619, TC-016644, TC-016665, TC-016697, TC-016718, TC-016738, TC-016757, TC-016778 | [TD-TC-016619.step2.totals.json](<../full_run Nov 30/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json>): `CK` → `ECA` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 8 | TC-016672–TC-016675, TC-016677, TC-016679, TC-016680, TC-016682 | [TD-TC-016672.json](<../full_run Nov 30/eca_telecheck_service_check/test_data/TD-TC-016672.json>): `expected approved` → `not supported for this card program (ATL105 10.8.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 16 | TC-016744–TC-016763, TC-016812 | [TD-TC-016744.json](<../full_run Nov 30/eca_telecheck_service_check/test_data/TD-TC-016744.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 31 | TC-016605, TC-016612, TC-016613, TC-016617, TC-016629, TC-016636, TC-016637, TC-016641, TC-016651, TC-016659, TC-016663, TC-016683, TC-016691, TC-016695, TC-016703, TC-016711, TC-016716, TC-016724, TC-016732, TC-016736, TC-016744, TC-016752, TC-016756, TC-016764, TC-016772, TC-016776, TC-016808–TC-016811, TC-016816 | TC-016605: `stored credential POS Entry Mode value of '10'` |

### A.34 ECA/TeleCheck Debit Proprietary (`eca_telecheck_debit_proprietary`)

Authorizer code (Appendix C): 36 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-026341–TC-026369, TC-026416–TC-026428, TC-026483–TC-026493, TC-026521–TC-026527, TC-026566–TC-026572, TC-026599, TC-026600, TC-026641 | [TD-TC-026341.json](<../full_run Nov 30/eca_telecheck_debit_proprietary/test_data/TD-TC-026341.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-026439, TC-026452, TC-026465, TC-026478, TC-026491, TC-026503, TC-026512, TC-026525 | [TD-TC-026439.step3.totals.json](<../full_run Nov 30/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-026643 | [TD-TC-026643.json](<../full_run Nov 30/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-026218, TC-026224, TC-026232, TC-026250, TC-026256, TC-026264, TC-026280, TC-026286, TC-026294, TC-026310, TC-026316, TC-026324, TC-026340, TC-026346, TC-026354, TC-026370, TC-026376, TC-026384, TC-026641–TC-026644 | TC-026218: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-026248, TC-026648, TC-026654 | [TD-TC-026248.json](<../full_run Nov 30/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-026430, TC-026434–TC-026439, TC-026447–TC-026452, TC-026460–TC-026465, TC-026473–TC-026478, TC-026486–TC-026491, TC-026498–TC-026503, TC-026511, TC-026512, TC-026524, TC-026525 | [TD-TC-026430.step2.completion.json](<../full_run Nov 30/eca_telecheck_debit_proprietary/test_data/TD-TC-026430.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; no ECA/TeleCheck Debit code in Appendix E - confirm.

### A.35 EDS EBT (`eds_ebt`)

Authorizer code (Appendix C): 82 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-047133–TC-047135, TC-047137, TC-047138 | [TD-TC-047133.json](<../full_run Nov 30/eds_ebt/test_data/TD-TC-047133.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-047238–TC-047270, TC-047355–TC-047361, TC-047391, TC-047392 | [TD-TC-047238.json](<../full_run Nov 30/eds_ebt/test_data/TD-TC-047238.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-047027, TC-047033, TC-047034, TC-047042, TC-047064, TC-047070, TC-047071, TC-047079, TC-047100, TC-047107, TC-047115, TC-047139, TC-047146, TC-047154, TC-047172, TC-047179, TC-047187, TC-047205, TC-047212, TC-047220, TC-047238, TC-047245, TC-047253, TC-047271, TC-047278, TC-047286, TC-047434, TC-047436–TC-047443, TC-047445 | TC-047027: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-047435 | TC-047435: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.36 ESI Loyalty (Canada) Stored Value (`esi_loyalty_canada_stored_value`)

Authorizer code (Appendix C): 24 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-021733, TC-021734, TC-021750, TC-021751, TC-021768, TC-021769, TC-021784, TC-021785, TC-021800, TC-021801, TC-021816, TC-021817, TC-021832, TC-021833, TC-021848, TC-021849, TC-021879, TC-021919, TC-021955, TC-021993, TC-022026, TC-022059, TC-022091, TC-022125, TC-022134, TC-022138, TC-022142, TC-022145, TC-022148, TC-022151, TC-022154, TC-022157, TC-022160, TC-022164, TC-022168, TC-022171, TC-022174, TC-022177, TC-022180, TC-022183, TC-022186, TC-022191, TC-022194, TC-022197, TC-022200, TC-022203, TC-022206, TC-022211, TC-022214, TC-022217, TC-022220, TC-022223, TC-022226, TC-022231, TC-022234, TC-022237, TC-022240, TC-022243, TC-022246, TC-022251, TC-022254, TC-022257, TC-022260, TC-022263, TC-022266, TC-022271, TC-022274, TC-022277, TC-022280, TC-022283 | [TD-TC-021733.step3.totals.json](<../full_run Nov 30/esi_loyalty_canada_stored_value/test_data/TD-TC-021733.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-021963, TC-021964, TC-021967 | [TD-TC-021963.json](<../full_run Nov 30/esi_loyalty_canada_stored_value/test_data/TD-TC-021963.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-021819–TC-021833, TC-022067–TC-022099, TC-022153, TC-022154, TC-022179, TC-022180, TC-022199, TC-022200, TC-022219, TC-022220, TC-022239, TC-022240, TC-022259, TC-022260, TC-022279, TC-022280, TC-022345 | [TD-TC-021819.json](<../full_run Nov 30/esi_loyalty_canada_stored_value/test_data/TD-TC-021819.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-021733, TC-021734, TC-021750, TC-021751, TC-021768, TC-021769, TC-021784, TC-021785, TC-021800, TC-021801, TC-021816, TC-021817, TC-021832, TC-021833, TC-021848, TC-021849, TC-021879, TC-021919, TC-021955, TC-021993, TC-022026, TC-022059, TC-022091, TC-022125 | [TD-TC-021733.step3.totals.json](<../full_run Nov 30/esi_loyalty_canada_stored_value/test_data/TD-TC-021733.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-021788–TC-021791, TC-021793–TC-021800, TC-021804–TC-021807, TC-021809–TC-021816, TC-021820–TC-021823, TC-021825–TC-021832, TC-022012, TC-022013, TC-022018, TC-022020, TC-022021, TC-022024, TC-022025, TC-022045, TC-022046, TC-022051, TC-022053, TC-022054, TC-022057, TC-022058, TC-022078, TC-022079, TC-022083, TC-022085, TC-022086, TC-022089, TC-022090, TC-022308, TC-022310 | [TD-TC-021788.step2.reversal.json](<../full_run Nov 30/esi_loyalty_canada_stored_value/test_data/TD-TC-021788.step2.reversal.json>): `1127` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-021852, TC-021858, TC-021859, TC-021867, TC-021891, TC-021897, TC-021898, TC-021906, TC-021930, TC-021937, TC-021945, TC-021968, TC-021975, TC-021983, TC-022001, TC-022008, TC-022016, TC-022034, TC-022041, TC-022049, TC-022067, TC-022074, TC-022082, TC-022100, TC-022107, TC-022115, TC-022343–TC-022351, TC-022353–TC-022355 | TC-021852: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-021870–TC-021876, TC-021879, TC-021910–TC-021916, TC-021919, TC-021929, TC-021948–TC-021952, TC-021955, TC-021986–TC-021990, TC-021993, TC-022019–TC-022023, TC-022026, TC-022052–TC-022056, TC-022059, TC-022084–TC-022088, TC-022091, TC-022118–TC-022122, TC-022125 | [TD-TC-021870.step2.completion.json](<../full_run Nov 30/esi_loyalty_canada_stored_value/test_data/TD-TC-021870.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.37 Everywhere Gift Card Stored Value (`everywhere_gift_card_stored_value`)

Authorizer code (Appendix C): 27 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-022369, TC-022370, TC-022386, TC-022387, TC-022404, TC-022405, TC-022420, TC-022421, TC-022436, TC-022437, TC-022452, TC-022453, TC-022468, TC-022469, TC-022484, TC-022485, TC-022515, TC-022555, TC-022591, TC-022629, TC-022662, TC-022695, TC-022727, TC-022761, TC-022770, TC-022774, TC-022778, TC-022781, TC-022784, TC-022787, TC-022790, TC-022793, TC-022796, TC-022800, TC-022804, TC-022807, TC-022810, TC-022813, TC-022816, TC-022819, TC-022822, TC-022827, TC-022830, TC-022833, TC-022836, TC-022839, TC-022842, TC-022847, TC-022850, TC-022853, TC-022856, TC-022859, TC-022862, TC-022867, TC-022870, TC-022873, TC-022876, TC-022879, TC-022882, TC-022887, TC-022890, TC-022893, TC-022896, TC-022899, TC-022902, TC-022907, TC-022910, TC-022913, TC-022916, TC-022919 | [TD-TC-022369.step3.totals.json](<../full_run Nov 30/everywhere_gift_card_stored_value/test_data/TD-TC-022369.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-022599, TC-022600, TC-022603 | [TD-TC-022599.json](<../full_run Nov 30/everywhere_gift_card_stored_value/test_data/TD-TC-022599.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-022455–TC-022469, TC-022703–TC-022735, TC-022789, TC-022790, TC-022815, TC-022816, TC-022835, TC-022836, TC-022855, TC-022856, TC-022875, TC-022876, TC-022895, TC-022896, TC-022915, TC-022916, TC-022981 | [TD-TC-022455.json](<../full_run Nov 30/everywhere_gift_card_stored_value/test_data/TD-TC-022455.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-022369, TC-022370, TC-022386, TC-022387, TC-022404, TC-022405, TC-022420, TC-022421, TC-022436, TC-022437, TC-022452, TC-022453, TC-022468, TC-022469, TC-022484, TC-022485, TC-022515, TC-022555, TC-022591, TC-022629, TC-022662, TC-022695, TC-022727, TC-022761 | [TD-TC-022369.step3.totals.json](<../full_run Nov 30/everywhere_gift_card_stored_value/test_data/TD-TC-022369.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-022424–TC-022427, TC-022429–TC-022436, TC-022440–TC-022443, TC-022445–TC-022452, TC-022456–TC-022459, TC-022461–TC-022468, TC-022648, TC-022649, TC-022654, TC-022656, TC-022657, TC-022660, TC-022661, TC-022681, TC-022682, TC-022687, TC-022689, TC-022690, TC-022693, TC-022694, TC-022714, TC-022715, TC-022719, TC-022721, TC-022722, TC-022725, TC-022726, TC-022944, TC-022946 | [TD-TC-022424.step2.reversal.json](<../full_run Nov 30/everywhere_gift_card_stored_value/test_data/TD-TC-022424.step2.reversal.json>): `0229` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-022488, TC-022494, TC-022495, TC-022503, TC-022527, TC-022533, TC-022534, TC-022542, TC-022566, TC-022573, TC-022581, TC-022604, TC-022611, TC-022619, TC-022637, TC-022644, TC-022652, TC-022670, TC-022677, TC-022685, TC-022703, TC-022710, TC-022718, TC-022736, TC-022743, TC-022751, TC-022979–TC-022987, TC-022989–TC-022991 | TC-022488: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-022506–TC-022512, TC-022515, TC-022546–TC-022552, TC-022555, TC-022565, TC-022584–TC-022588, TC-022591, TC-022622–TC-022626, TC-022629, TC-022655–TC-022659, TC-022662, TC-022688–TC-022692, TC-022695, TC-022720–TC-022724, TC-022727, TC-022754–TC-022758, TC-022761 | [TD-TC-022506.step2.completion.json](<../full_run Nov 30/everywhere_gift_card_stored_value/test_data/TD-TC-022506.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.38 First Data Loyalty solutions Loyalty (`first_data_loyalty_solutions_loyalty`)

Authorizer code (Appendix C): 35 · Card Types sent: 040 (366) · 234 test cases, 391 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-025993–TC-025998 | [TD-TC-025993.json](<../full_run Nov 30/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025993.json>): `expected approved` → `not supported for this card program (ATL105 10.9.2)` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 10 | TC-025915, TC-025916, TC-025952, TC-025953, TC-025986, TC-026024, TC-026056, TC-026088, TC-026119, TC-026152 | [TD-TC-025915.step3.totals.json](<../full_run Nov 30/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 28 | TC-025890, TC-025896, TC-025897, TC-025905, TC-025926, TC-025932, TC-025933, TC-025941, TC-025961, TC-025976, TC-025999, TC-026014, TC-026031, TC-026046, TC-026063, TC-026078, TC-026095, TC-026110, TC-026127, TC-026142, TC-026207–TC-026216 | TC-025890: `stored credential POS Entry Mode value of '10'` |
| DF-16 | Test data does not meet the test case's own rule check | Low | 106 | TC-025960, TC-025961, TC-025976–TC-025980, TC-025983–TC-025999, TC-026014–TC-026018, TC-026021–TC-026031, TC-026046–TC-026050, TC-026053–TC-026063, TC-026078–TC-026082, TC-026085–TC-026095, TC-026110–TC-026113, TC-026116–TC-026127, TC-026142–TC-026146, TC-026149–TC-026175, TC-026179–TC-026183, TC-026190, TC-026192, TC-026194, TC-026196, TC-026198, TC-026202–TC-026206 | [TD-TC-025960.step1.purchase.json](<../full_run Nov 30/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json>): `Table 005 is not sent` → `Correct the test data (or the rule check) so that the assertion holds.` |

### A.39 First Data Standard Gift Card Stored Value (`first_data_standard_gift_card_stored_value`)

Authorizer code (Appendix C): 55 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-036655, TC-036656, TC-036672, TC-036673, TC-036690, TC-036691, TC-036706, TC-036707, TC-036722, TC-036723, TC-036738, TC-036739, TC-036754, TC-036755, TC-036770, TC-036771, TC-036801, TC-036841, TC-036877, TC-036915, TC-036948, TC-036981, TC-037013, TC-037047, TC-037056, TC-037060, TC-037064, TC-037067, TC-037070, TC-037073, TC-037076, TC-037079, TC-037082, TC-037086, TC-037090, TC-037093, TC-037096, TC-037099, TC-037102, TC-037105, TC-037108, TC-037113, TC-037116, TC-037119, TC-037122, TC-037125, TC-037128, TC-037133, TC-037136, TC-037139, TC-037142, TC-037145, TC-037148, TC-037153, TC-037156, TC-037159, TC-037162, TC-037165, TC-037168, TC-037173, TC-037176, TC-037179, TC-037182, TC-037185, TC-037188, TC-037193, TC-037196, TC-037199, TC-037202, TC-037205 | [TD-TC-036655.step3.totals.json](<../full_run Nov 30/first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-036885, TC-036886, TC-036889 | [TD-TC-036885.json](<../full_run Nov 30/first_data_standard_gift_card_stored_value/test_data/TD-TC-036885.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-036741–TC-036755, TC-036989–TC-037021, TC-037075, TC-037076, TC-037101, TC-037102, TC-037121, TC-037122, TC-037141, TC-037142, TC-037161, TC-037162, TC-037181, TC-037182, TC-037201, TC-037202, TC-037267 | [TD-TC-036741.json](<../full_run Nov 30/first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-036655, TC-036656, TC-036672, TC-036673, TC-036690, TC-036691, TC-036706, TC-036707, TC-036722, TC-036723, TC-036738, TC-036739, TC-036754, TC-036755, TC-036770, TC-036771, TC-036801, TC-036841, TC-036877, TC-036915, TC-036948, TC-036981, TC-037013, TC-037047 | [TD-TC-036655.step3.totals.json](<../full_run Nov 30/first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-036710–TC-036713, TC-036715–TC-036722, TC-036726–TC-036729, TC-036731–TC-036738, TC-036742–TC-036745, TC-036747–TC-036754, TC-036934, TC-036935, TC-036940, TC-036942, TC-036943, TC-036946, TC-036947, TC-036967, TC-036968, TC-036973, TC-036975, TC-036976, TC-036979, TC-036980, TC-037000, TC-037001, TC-037005, TC-037007, TC-037008, TC-037011, TC-037012, TC-037230, TC-037232 | [TD-TC-036710.step2.reversal.json](<../full_run Nov 30/first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json>): `0632` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-036774, TC-036780, TC-036781, TC-036789, TC-036813, TC-036819, TC-036820, TC-036828, TC-036852, TC-036859, TC-036867, TC-036890, TC-036897, TC-036905, TC-036923, TC-036930, TC-036938, TC-036956, TC-036963, TC-036971, TC-036989, TC-036996, TC-037004, TC-037022, TC-037029, TC-037037, TC-037265–TC-037273, TC-037275–TC-037277 | TC-036774: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-036792–TC-036798, TC-036801, TC-036832–TC-036838, TC-036841, TC-036851, TC-036870–TC-036874, TC-036877, TC-036908–TC-036912, TC-036915, TC-036941–TC-036945, TC-036948, TC-036974–TC-036978, TC-036981, TC-037006–TC-037010, TC-037013, TC-037040–TC-037044, TC-037047 | [TD-TC-036792.step2.completion.json](<../full_run Nov 30/first_data_standard_gift_card_stored_value/test_data/TD-TC-036792.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.40 Fleet One Fleet (`fleet_one_fleet`)

Authorizer code (Appendix C): 96 · Card Types sent: 001 (495) · 329 test cases, 521 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | 327 | TC-051023–TC-051357, TC-051361–TC-051383 | [TD-TC-051023.step1.purchase.json](<../full_run Nov 30/fleet_one_fleet/test_data/TD-TC-051023.step1.purchase.json>): `001` → `071 (Fleet One)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 42 | TC-051165–TC-051196, TC-051283–TC-051294, TC-051351, TC-051362 | [TD-TC-051165.json](<../full_run Nov 30/fleet_one_fleet/test_data/TD-TC-051165.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-051239, TC-051252, TC-051265, TC-051278, TC-051291, TC-051303 | [TD-TC-051239.step3.totals.json](<../full_run Nov 30/fleet_one_fleet/test_data/TD-TC-051239.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-051363 | [TD-TC-051363.json](<../full_run Nov 30/fleet_one_fleet/test_data/TD-TC-051363.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-051024, TC-051031, TC-051040, TC-051065, TC-051072, TC-051081, TC-051098, TC-051105, TC-051114, TC-051131, TC-051138, TC-051147, TC-051164, TC-051171, TC-051180, TC-051197, TC-051204, TC-051213, TC-051345–TC-051363 | TC-051024: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-051062, TC-051368, TC-051378 | [TD-TC-051062.json](<../full_run Nov 30/fleet_one_fleet/test_data/TD-TC-051062.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-051230, TC-051234–TC-051239, TC-051247–TC-051252, TC-051260–TC-051265, TC-051273–TC-051278, TC-051286–TC-051291, TC-051298–TC-051303 | [TD-TC-051230.step2.completion.json](<../full_run Nov 30/fleet_one_fleet/test_data/TD-TC-051230.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.41 FleetCor Fleet (`fleetcor_fleet`)

Authorizer code (Appendix C): 21 · Card Types sent: 001 (495) · 329 test cases, 521 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 42 | TC-020865–TC-020896, TC-020983–TC-020994, TC-021051, TC-021062 | [TD-TC-020865.json](<../full_run Nov 30/fleetcor_fleet/test_data/TD-TC-020865.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-020939, TC-020952, TC-020965, TC-020978, TC-020991, TC-021003 | [TD-TC-020939.step3.totals.json](<../full_run Nov 30/fleetcor_fleet/test_data/TD-TC-020939.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-021063 | [TD-TC-021063.json](<../full_run Nov 30/fleetcor_fleet/test_data/TD-TC-021063.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-020724, TC-020731, TC-020740, TC-020765, TC-020772, TC-020781, TC-020798, TC-020805, TC-020814, TC-020831, TC-020838, TC-020847, TC-020864, TC-020871, TC-020880, TC-020897, TC-020904, TC-020913, TC-021045–TC-021063 | TC-020724: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-020762, TC-021068, TC-021078 | [TD-TC-020762.json](<../full_run Nov 30/fleetcor_fleet/test_data/TD-TC-020762.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-020930, TC-020934–TC-020939, TC-020947–TC-020952, TC-020960–TC-020965, TC-020973–TC-020978, TC-020986–TC-020991, TC-020998–TC-021003 | [TD-TC-020930.step2.completion.json](<../full_run Nov 30/fleetcor_fleet/test_data/TD-TC-020930.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 001 (BUYPASS fleet) sent; no FleetCor code in Appendix E - confirm.

### A.42 Fleetcor2 Fleet (`fleetcor2_fleet`)

Authorizer code (Appendix C): 15 · Card Types sent: 001 (581) · 378 test cases, 619 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 49 | TC-017903–TC-017934, TC-018021–TC-018032, TC-018083–TC-018090, TC-018158 | [TD-TC-017903.json](<../full_run Nov 30/fleetcor2_fleet/test_data/TD-TC-017903.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-017977, TC-017990, TC-018003, TC-018016, TC-018029, TC-018041 | [TD-TC-017977.step3.totals.json](<../full_run Nov 30/fleetcor2_fleet/test_data/TD-TC-017977.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-018148, TC-018154 | [TD-TC-018148.json](<../full_run Nov 30/fleetcor2_fleet/test_data/TD-TC-018148.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 35 | TC-017764, TC-017771, TC-017780, TC-017803, TC-017810, TC-017819, TC-017836, TC-017843, TC-017852, TC-017869, TC-017876, TC-017885, TC-017902, TC-017909, TC-017918, TC-017935, TC-017942, TC-017951, TC-018142–TC-018158 | TC-017764: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-017800, TC-018162, TC-018171 | [TD-TC-017800.json](<../full_run Nov 30/fleetcor2_fleet/test_data/TD-TC-017800.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-017968, TC-017972–TC-017977, TC-017985–TC-017990, TC-017998–TC-018003, TC-018011–TC-018016, TC-018024–TC-018029, TC-018036–TC-018041 | [TD-TC-017968.step2.completion.json](<../full_run Nov 30/fleetcor2_fleet/test_data/TD-TC-017968.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 001 (BUYPASS fleet) sent; no Fleetcor2 code in Appendix E - confirm.

### A.43 Gascard Fleet (`gascard_fleet`)

Authorizer code (Appendix C): 73 · Card Types sent: 001 (581) · 378 test cases, 619 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | 376 | TC-044277–TC-044668, TC-044671–TC-044690 | [TD-TC-044277.step1.purchase.json](<../full_run Nov 30/gascard_fleet/test_data/TD-TC-044277.step1.purchase.json>): `001` → `081 (Fuelman/Gascard)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 49 | TC-044417–TC-044448, TC-044535–TC-044546, TC-044597–TC-044604, TC-044672 | [TD-TC-044417.json](<../full_run Nov 30/gascard_fleet/test_data/TD-TC-044417.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-044491, TC-044504, TC-044517, TC-044530, TC-044543, TC-044555 | [TD-TC-044491.step3.totals.json](<../full_run Nov 30/gascard_fleet/test_data/TD-TC-044491.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-044662, TC-044668 | [TD-TC-044662.json](<../full_run Nov 30/gascard_fleet/test_data/TD-TC-044662.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 35 | TC-044278, TC-044285, TC-044294, TC-044317, TC-044324, TC-044333, TC-044350, TC-044357, TC-044366, TC-044383, TC-044390, TC-044399, TC-044416, TC-044423, TC-044432, TC-044449, TC-044456, TC-044465, TC-044656–TC-044672 | TC-044278: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-044314, TC-044676, TC-044685 | [TD-TC-044314.json](<../full_run Nov 30/gascard_fleet/test_data/TD-TC-044314.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-044482, TC-044486–TC-044491, TC-044499–TC-044504, TC-044512–TC-044517, TC-044525–TC-044530, TC-044538–TC-044543, TC-044550–TC-044555 | [TD-TC-044482.step2.completion.json](<../full_run Nov 30/gascard_fleet/test_data/TD-TC-044482.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.44 HRS Stored Value (`hrs_stored_value`)

Authorizer code (Appendix C): 49 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-034123, TC-034124, TC-034140, TC-034141, TC-034158, TC-034159, TC-034174, TC-034175, TC-034190, TC-034191, TC-034206, TC-034207, TC-034222, TC-034223, TC-034238, TC-034239, TC-034269, TC-034309, TC-034345, TC-034383, TC-034416, TC-034449, TC-034481, TC-034515, TC-034524, TC-034528, TC-034532, TC-034535, TC-034538, TC-034541, TC-034544, TC-034547, TC-034550, TC-034554, TC-034558, TC-034561, TC-034564, TC-034567, TC-034570, TC-034573, TC-034576, TC-034581, TC-034584, TC-034587, TC-034590, TC-034593, TC-034596, TC-034601, TC-034604, TC-034607, TC-034610, TC-034613, TC-034616, TC-034621, TC-034624, TC-034627, TC-034630, TC-034633, TC-034636, TC-034641, TC-034644, TC-034647, TC-034650, TC-034653, TC-034656, TC-034661, TC-034664, TC-034667, TC-034670, TC-034673 | [TD-TC-034123.step3.totals.json](<../full_run Nov 30/hrs_stored_value/test_data/TD-TC-034123.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-034353, TC-034354, TC-034357 | [TD-TC-034353.json](<../full_run Nov 30/hrs_stored_value/test_data/TD-TC-034353.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-034209–TC-034223, TC-034457–TC-034489, TC-034543, TC-034544, TC-034569, TC-034570, TC-034589, TC-034590, TC-034609, TC-034610, TC-034629, TC-034630, TC-034649, TC-034650, TC-034669, TC-034670, TC-034735 | [TD-TC-034209.json](<../full_run Nov 30/hrs_stored_value/test_data/TD-TC-034209.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-034123, TC-034124, TC-034140, TC-034141, TC-034158, TC-034159, TC-034174, TC-034175, TC-034190, TC-034191, TC-034206, TC-034207, TC-034222, TC-034223, TC-034238, TC-034239, TC-034269, TC-034309, TC-034345, TC-034383, TC-034416, TC-034449, TC-034481, TC-034515 | [TD-TC-034123.step3.totals.json](<../full_run Nov 30/hrs_stored_value/test_data/TD-TC-034123.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-034178–TC-034181, TC-034183–TC-034190, TC-034194–TC-034197, TC-034199–TC-034206, TC-034210–TC-034213, TC-034215–TC-034222, TC-034402, TC-034403, TC-034408, TC-034410, TC-034411, TC-034414, TC-034415, TC-034435, TC-034436, TC-034441, TC-034443, TC-034444, TC-034447, TC-034448, TC-034468, TC-034469, TC-034473, TC-034475, TC-034476, TC-034479, TC-034480, TC-034698, TC-034700 | [TD-TC-034178.step2.reversal.json](<../full_run Nov 30/hrs_stored_value/test_data/TD-TC-034178.step2.reversal.json>): `0732` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-034242, TC-034248, TC-034249, TC-034257, TC-034281, TC-034287, TC-034288, TC-034296, TC-034320, TC-034327, TC-034335, TC-034358, TC-034365, TC-034373, TC-034391, TC-034398, TC-034406, TC-034424, TC-034431, TC-034439, TC-034457, TC-034464, TC-034472, TC-034490, TC-034497, TC-034505, TC-034733–TC-034741, TC-034743–TC-034745 | TC-034242: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-034260–TC-034266, TC-034269, TC-034300–TC-034306, TC-034309, TC-034319, TC-034338–TC-034342, TC-034345, TC-034376–TC-034380, TC-034383, TC-034409–TC-034413, TC-034416, TC-034442–TC-034446, TC-034449, TC-034474–TC-034478, TC-034481, TC-034508–TC-034512, TC-034515 | [TD-TC-034260.step2.completion.json](<../full_run Nov 30/hrs_stored_value/test_data/TD-TC-034260.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.45 HSBC Direct Proprietary (`hsbc_direct_proprietary`)

Authorizer code (Appendix C): 37 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-026783–TC-026811, TC-026858–TC-026870, TC-026925–TC-026935, TC-026963–TC-026969, TC-027008–TC-027014, TC-027041, TC-027042, TC-027083 | [TD-TC-026783.json](<../full_run Nov 30/hsbc_direct_proprietary/test_data/TD-TC-026783.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-026881, TC-026894, TC-026907, TC-026920, TC-026933, TC-026945, TC-026954, TC-026967 | [TD-TC-026881.step3.totals.json](<../full_run Nov 30/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-027085 | [TD-TC-027085.json](<../full_run Nov 30/hsbc_direct_proprietary/test_data/TD-TC-027085.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-026660, TC-026666, TC-026674, TC-026692, TC-026698, TC-026706, TC-026722, TC-026728, TC-026736, TC-026752, TC-026758, TC-026766, TC-026782, TC-026788, TC-026796, TC-026812, TC-026818, TC-026826, TC-027083–TC-027086 | TC-026660: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-026690, TC-027090, TC-027096 | [TD-TC-026690.json](<../full_run Nov 30/hsbc_direct_proprietary/test_data/TD-TC-026690.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-026872, TC-026876–TC-026881, TC-026889–TC-026894, TC-026902–TC-026907, TC-026915–TC-026920, TC-026928–TC-026933, TC-026940–TC-026945, TC-026953, TC-026954, TC-026966, TC-026967 | [TD-TC-026872.step2.completion.json](<../full_run Nov 30/hsbc_direct_proprietary/test_data/TD-TC-026872.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; no HSBC code in Appendix E - 056 Generic proprietary?.

### A.46 HSBC PayPoint Proprietary (`hsbc_paypoint_proprietary`)

Authorizer code (Appendix C): 56 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-037402–TC-037430, TC-037477–TC-037489, TC-037544–TC-037554, TC-037582–TC-037588, TC-037627–TC-037633, TC-037660, TC-037661, TC-037702 | [TD-TC-037402.json](<../full_run Nov 30/hsbc_paypoint_proprietary/test_data/TD-TC-037402.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-037500, TC-037513, TC-037526, TC-037539, TC-037552, TC-037564, TC-037573, TC-037586 | [TD-TC-037500.step3.totals.json](<../full_run Nov 30/hsbc_paypoint_proprietary/test_data/TD-TC-037500.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-037704 | [TD-TC-037704.json](<../full_run Nov 30/hsbc_paypoint_proprietary/test_data/TD-TC-037704.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-037279, TC-037285, TC-037293, TC-037311, TC-037317, TC-037325, TC-037341, TC-037347, TC-037355, TC-037371, TC-037377, TC-037385, TC-037401, TC-037407, TC-037415, TC-037431, TC-037437, TC-037445, TC-037702–TC-037705 | TC-037279: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-037309, TC-037709, TC-037715 | [TD-TC-037309.json](<../full_run Nov 30/hsbc_paypoint_proprietary/test_data/TD-TC-037309.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-037491, TC-037495–TC-037500, TC-037508–TC-037513, TC-037521–TC-037526, TC-037534–TC-037539, TC-037547–TC-037552, TC-037559–TC-037564, TC-037572, TC-037573, TC-037585, TC-037586 | [TD-TC-037491.step2.completion.json](<../full_run Nov 30/hsbc_paypoint_proprietary/test_data/TD-TC-037491.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; no HSBC code in Appendix E - 056 Generic proprietary?.

### A.47 InComm Stored Value (`incomm_stored_value`)

Authorizer code (Appendix C): 16 · Card Types sent: 078 (831) · 555 test cases, 924 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 76 | TC-018190, TC-018191, TC-018207, TC-018208, TC-018225, TC-018226, TC-018241, TC-018242, TC-018257, TC-018258, TC-018273, TC-018274, TC-018289, TC-018290, TC-018305, TC-018306, TC-018336, TC-018376, TC-018412, TC-018449, TC-018482, TC-018515, TC-018547, TC-018581, TC-018590, TC-018594, TC-018598, TC-018601, TC-018604, TC-018607, TC-018610, TC-018613, TC-018616, TC-018620, TC-018624, TC-018627, TC-018630, TC-018633, TC-018636, TC-018639, TC-018642, TC-018647, TC-018650, TC-018653, TC-018656, TC-018659, TC-018662, TC-018667, TC-018670, TC-018673, TC-018676, TC-018679, TC-018682, TC-018687, TC-018690, TC-018693, TC-018696, TC-018699, TC-018702, TC-018707, TC-018710, TC-018713, TC-018716, TC-018719, TC-018722, TC-018727, TC-018730, TC-018733, TC-018736, TC-018739, TC-018742, TC-018747, TC-018750, TC-018753, TC-018756, TC-018759 | [TD-TC-018190.step3.totals.json](<../full_run Nov 30/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 2 | TC-018420, TC-018421 | [TD-TC-018420.json](<../full_run Nov 30/incomm_stored_value/test_data/TD-TC-018420.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 59 | TC-018276–TC-018290, TC-018523–TC-018555, TC-018609, TC-018610, TC-018635, TC-018636, TC-018655, TC-018656, TC-018675, TC-018676, TC-018695, TC-018696, TC-018715, TC-018716, TC-018735, TC-018736, TC-018755, TC-018756 | [TD-TC-018276.json](<../full_run Nov 30/incomm_stored_value/test_data/TD-TC-018276.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-018190, TC-018191, TC-018207, TC-018208, TC-018225, TC-018226, TC-018241, TC-018242, TC-018257, TC-018258, TC-018273, TC-018274, TC-018289, TC-018290, TC-018305, TC-018306, TC-018336, TC-018376, TC-018412, TC-018449, TC-018482, TC-018515, TC-018547, TC-018581 | [TD-TC-018190.step3.totals.json](<../full_run Nov 30/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-018245–TC-018248, TC-018250–TC-018257, TC-018261–TC-018264, TC-018266–TC-018273, TC-018277–TC-018280, TC-018282–TC-018289, TC-018468, TC-018469, TC-018474, TC-018476, TC-018477, TC-018480, TC-018481, TC-018501, TC-018502, TC-018507, TC-018509, TC-018510, TC-018513, TC-018514, TC-018534, TC-018535, TC-018539, TC-018541, TC-018542, TC-018545, TC-018546, TC-018784, TC-018786 | [TD-TC-018245.step2.reversal.json](<../full_run Nov 30/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json>): `0431` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-018309, TC-018315, TC-018316, TC-018324, TC-018348, TC-018354, TC-018355, TC-018363, TC-018387, TC-018394, TC-018402, TC-018424, TC-018431, TC-018439, TC-018457, TC-018464, TC-018472, TC-018490, TC-018497, TC-018505, TC-018523, TC-018530, TC-018538, TC-018556, TC-018563, TC-018571, TC-018819–TC-018827, TC-018829–TC-018831 | TC-018309: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-018327–TC-018333, TC-018336, TC-018367–TC-018373, TC-018376, TC-018386, TC-018405–TC-018409, TC-018412, TC-018442–TC-018446, TC-018449, TC-018475–TC-018479, TC-018482, TC-018508–TC-018512, TC-018515, TC-018540–TC-018544, TC-018547, TC-018574–TC-018578, TC-018581 | [TD-TC-018327.step2.completion.json](<../full_run Nov 30/incomm_stored_value/test_data/TD-TC-018327.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.48 Interlink Debit (`interlink_debit`)

Authorizer code (Appendix C): 48 · Card Types sent: 011 (666) · 413 test cases, 715 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 9 | TC-033464, TC-033482, TC-033483, TC-033485, TC-033510, TC-033548, TC-033583, TC-033618, TC-033653 | [TD-TC-033464.step3.timeout-reversal.json](<../full_run Nov 30/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-033471, TC-033517, TC-033553, TC-033588, TC-033623, TC-033658 | [TD-TC-033471.step3.totals.json](<../full_run Nov 30/interlink_debit/test_data/TD-TC-033471.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 33 | TC-033442, TC-033449, TC-033450, TC-033460, TC-033487, TC-033494, TC-033495, TC-033505, TC-033526, TC-033534, TC-033544, TC-033561, TC-033569, TC-033579, TC-033596, TC-033604, TC-033614, TC-033631, TC-033639, TC-033649, TC-033787–TC-033792, TC-033794–TC-033803 | TC-033442: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 78 | TC-033343, TC-033346–TC-033348, TC-033361, TC-033364–TC-033366, TC-033379, TC-033382–TC-033384, TC-033396, TC-033399–TC-033401, TC-033413, TC-033416–TC-033418, TC-033430, TC-033433–TC-033435, TC-033439, TC-033440, TC-033461–TC-033468, TC-033470, TC-033471, TC-033507–TC-033514, TC-033516, TC-033517, TC-033545–TC-033550, TC-033552, TC-033553, TC-033580–TC-033585, TC-033587, TC-033588, TC-033615–TC-033620, TC-033622, TC-033623, TC-033650–TC-033655, TC-033657, TC-033658 | [TD-TC-033343.step2.timeout-reversal.json](<../full_run Nov 30/interlink_debit/test_data/TD-TC-033343.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.49 Interlink PINless POS Debit (`interlink_pinless_debit`)

Authorizer code (Appendix C): 48 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-033804–TC-034109 | [TD-TC-033804.json](<../full_run Nov 30/interlink_pinless_debit/test_data/TD-TC-033804.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-033895–TC-033897, TC-033899, TC-033901, TC-033903 | [TD-TC-033895.json](<../full_run Nov 30/interlink_pinless_debit/test_data/TD-TC-033895.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-033988–TC-034015, TC-034064–TC-034066 | [TD-TC-033988.json](<../full_run Nov 30/interlink_pinless_debit/test_data/TD-TC-033988.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-033932–TC-033986, TC-034058–TC-034063, TC-034074, TC-034075, TC-034083, TC-034084, TC-034090, TC-034091, TC-034097, TC-034098 | [TD-TC-033932.json](<../full_run Nov 30/interlink_pinless_debit/test_data/TD-TC-033932.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-033816, TC-033817, TC-033821–TC-033826, TC-033848, TC-033849, TC-033854–TC-033859, TC-033878, TC-033879, TC-033883–TC-033888, TC-033915, TC-033916, TC-033920–TC-033925, TC-033943, TC-033944, TC-033948–TC-033953, TC-033971, TC-033972, TC-033976–TC-033981, TC-033999, TC-034000, TC-034003–TC-034008, TC-034027, TC-034028, TC-034032–TC-034037 | [TD-TC-033816.step2.timeout-reversal.json](<../full_run Nov 30/interlink_pinless_debit/test_data/TD-TC-033816.step2.timeout-reversal.json>): `0128` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-033816, TC-033817, TC-033821–TC-033827, TC-033848, TC-033849, TC-033854–TC-033860, TC-033878, TC-033879, TC-033883–TC-033889, TC-033915, TC-033916, TC-033920–TC-033926, TC-034027, TC-034028, TC-034032–TC-034038, TC-034045, TC-034049, TC-034053, TC-034056, TC-034068, TC-034100–TC-034106 | [TD-TC-033816.step1.purchase.json](<../full_run Nov 30/interlink_pinless_debit/test_data/TD-TC-033816.step1.purchase.json>): `0128` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-033805, TC-033811, TC-033812, TC-033818, TC-033837, TC-033843, TC-033844, TC-033850, TC-033867, TC-033874, TC-033880, TC-033904, TC-033911, TC-033917, TC-033932, TC-033939, TC-033945, TC-033960, TC-033967, TC-033973, TC-033988, TC-033995, TC-034001, TC-034016, TC-034023, TC-034029, TC-034100–TC-034106, TC-034109 | TC-033805: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-033821, TC-033824–TC-033826, TC-033854, TC-033857–TC-033859, TC-033883, TC-033886–TC-033888, TC-033901, TC-033920, TC-033923–TC-033925, TC-033948, TC-033951–TC-033953, TC-033976, TC-033979–TC-033981, TC-034003, TC-034006–TC-034008, TC-034032, TC-034035–TC-034037 | [TD-TC-033821.step2.timeout-reversal.json](<../full_run Nov 30/interlink_pinless_debit/test_data/TD-TC-033821.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.50 Jeanie Direct Debit (`jeanie_direct_debit`)

Authorizer code (Appendix C): 97 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-051482, TC-051494, TC-051495, TC-051497, TC-051521, TC-051556, TC-051591 | [TD-TC-051482.step3.timeout-reversal.json](<../full_run Nov 30/jeanie_direct_debit/test_data/TD-TC-051482.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-051487, TC-051526, TC-051561, TC-051596 | [TD-TC-051487.step3.totals.json](<../full_run Nov 30/jeanie_direct_debit/test_data/TD-TC-051487.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-051691 | [TD-TC-051691.json](<../full_run Nov 30/jeanie_direct_debit/test_data/TD-TC-051691.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-051459, TC-051467, TC-051477, TC-051498, TC-051506, TC-051516, TC-051533, TC-051541, TC-051551, TC-051568, TC-051576, TC-051586, TC-051690–TC-051696 | TC-051459: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-051393, TC-051396–TC-051398, TC-051411, TC-051414–TC-051416, TC-051429, TC-051432–TC-051434, TC-051447, TC-051450–TC-051452, TC-051457, TC-051458, TC-051479–TC-051484, TC-051486, TC-051487, TC-051518–TC-051523, TC-051525, TC-051526, TC-051553–TC-051558, TC-051560, TC-051561, TC-051588–TC-051593, TC-051595, TC-051596 | [TD-TC-051393.step2.timeout-reversal.json](<../full_run Nov 30/jeanie_direct_debit/test_data/TD-TC-051393.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.51 Jeanie Direct PINless POS Debit (`jeanie_direct_pinless_debit`)

Authorizer code (Appendix C): 97 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-051697–TC-052002 | [TD-TC-051697.json](<../full_run Nov 30/jeanie_direct_pinless_debit/test_data/TD-TC-051697.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-051788–TC-051790, TC-051792, TC-051794, TC-051796 | [TD-TC-051788.json](<../full_run Nov 30/jeanie_direct_pinless_debit/test_data/TD-TC-051788.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-051881–TC-051908, TC-051957–TC-051959 | [TD-TC-051881.json](<../full_run Nov 30/jeanie_direct_pinless_debit/test_data/TD-TC-051881.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-051825–TC-051879, TC-051951–TC-051956, TC-051967, TC-051968, TC-051976, TC-051977, TC-051983, TC-051984, TC-051990, TC-051991 | [TD-TC-051825.json](<../full_run Nov 30/jeanie_direct_pinless_debit/test_data/TD-TC-051825.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-051709, TC-051710, TC-051714–TC-051719, TC-051741, TC-051742, TC-051747–TC-051752, TC-051771, TC-051772, TC-051776–TC-051781, TC-051808, TC-051809, TC-051813–TC-051818, TC-051836, TC-051837, TC-051841–TC-051846, TC-051864, TC-051865, TC-051869–TC-051874, TC-051892, TC-051893, TC-051896–TC-051901, TC-051920, TC-051921, TC-051925–TC-051930 | [TD-TC-051709.step2.timeout-reversal.json](<../full_run Nov 30/jeanie_direct_pinless_debit/test_data/TD-TC-051709.step2.timeout-reversal.json>): `0431` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-051709, TC-051710, TC-051714–TC-051720, TC-051741, TC-051742, TC-051747–TC-051753, TC-051771, TC-051772, TC-051776–TC-051782, TC-051808, TC-051809, TC-051813–TC-051819, TC-051920, TC-051921, TC-051925–TC-051931, TC-051938, TC-051942, TC-051946, TC-051949, TC-051961, TC-051993–TC-051999 | [TD-TC-051709.step1.purchase.json](<../full_run Nov 30/jeanie_direct_pinless_debit/test_data/TD-TC-051709.step1.purchase.json>): `0431` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-051698, TC-051704, TC-051705, TC-051711, TC-051730, TC-051736, TC-051737, TC-051743, TC-051760, TC-051767, TC-051773, TC-051797, TC-051804, TC-051810, TC-051825, TC-051832, TC-051838, TC-051853, TC-051860, TC-051866, TC-051881, TC-051888, TC-051894, TC-051909, TC-051916, TC-051922, TC-051993–TC-051999, TC-052002 | TC-051698: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-051714, TC-051717–TC-051719, TC-051747, TC-051750–TC-051752, TC-051776, TC-051779–TC-051781, TC-051794, TC-051813, TC-051816–TC-051818, TC-051841, TC-051844–TC-051846, TC-051869, TC-051872–TC-051874, TC-051896, TC-051899–TC-051901, TC-051925, TC-051928–TC-051930 | [TD-TC-051714.step2.timeout-reversal.json](<../full_run Nov 30/jeanie_direct_pinless_debit/test_data/TD-TC-051714.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.52 Kentucky EBT (`kentucky_ebt`)

Authorizer code (Appendix C): 75 (eWIC) · Card Types sent: 073 (542) · 372 test cases, 593 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-02 | eWIC BRs (Nevada, Kentucky, ACS WIC) send the EBT food stamp Card Type 073 instead of the eWIC Card Type 086 | High | 369 | TC-045125–TC-045551, TC-045556, TC-045558 | [TD-TC-045125.json](<../full_run Nov 30/kentucky_ebt/test_data/TD-TC-045125.json>): `073` → `086 (eWIC)` |
| DF-05 | Totals Request uses the Card Label of another program | Medium | 24 | TC-045144, TC-045173, TC-045199, TC-045230, TC-045254, TC-045278, TC-045301, TC-045326, TC-045346, TC-045365, TC-045384, TC-045400, TC-045416, TC-045432, TC-045448, TC-045464, TC-045469, TC-045473, TC-045477, TC-045480, TC-045483, TC-045486, TC-045489, TC-045492 | [TD-TC-045144.step2.totals.json](<../full_run Nov 30/kentucky_ebt/test_data/TD-TC-045144.step2.totals.json>): `EF` → `EWIC` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-045205–TC-045207, TC-045210, TC-045211 | [TD-TC-045205.json](<../full_run Nov 30/kentucky_ebt/test_data/TD-TC-045205.json>): `expected approved` → `not supported for this card program (ATL105 10.5.5.1/10.5.5.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 36 | TC-045284–TC-045307, TC-045436–TC-045450, TC-045488, TC-045489 | [TD-TC-045284.json](<../full_run Nov 30/kentucky_ebt/test_data/TD-TC-045284.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-045346, TC-045365, TC-045384, TC-045400, TC-045416, TC-045432, TC-045448, TC-045464 | [TD-TC-045346.step3.totals.json](<../full_run Nov 30/kentucky_ebt/test_data/TD-TC-045346.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-045126, TC-045132, TC-045133, TC-045139, TC-045154, TC-045160, TC-045161, TC-045167, TC-045181, TC-045188, TC-045194, TC-045212, TC-045219, TC-045225, TC-045236, TC-045243, TC-045249, TC-045260, TC-045267, TC-045273, TC-045284, TC-045291, TC-045297, TC-045308, TC-045315, TC-045321, TC-045545, TC-045546, TC-045548–TC-045556, TC-045558 | TC-045126: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 45 | TC-045338–TC-045343, TC-045346, TC-045357–TC-045362, TC-045365, TC-045371, TC-045378–TC-045381, TC-045384, TC-045394–TC-045397, TC-045400, TC-045410–TC-045413, TC-045416, TC-045426–TC-045429, TC-045432, TC-045442–TC-045445, TC-045448, TC-045458–TC-045461, TC-045464 | [TD-TC-045338.step2.completion.json](<../full_run Nov 30/kentucky_ebt/test_data/TD-TC-045338.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.53 LML Check Service Check (`lml_check_service_check`)

Authorizer code (Appendix C): 89 · Card Types sent: 041 (173) · 177 test cases, 185 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 8 | TC-049478–TC-049481, TC-049483, TC-049485, TC-049486, TC-049488 | [TD-TC-049478.json](<../full_run Nov 30/lml_check_service_check/test_data/TD-TC-049478.json>): `expected approved` → `not supported for this card program (ATL105 10.8.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 15 | TC-049550–TC-049569 | [TD-TC-049550.json](<../full_run Nov 30/lml_check_service_check/test_data/TD-TC-049550.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-049414, TC-049420, TC-049421, TC-049425, TC-049437, TC-049443, TC-049444, TC-049448, TC-049458, TC-049465, TC-049469, TC-049489, TC-049496, TC-049500, TC-049509, TC-049516, TC-049521, TC-049523, TC-049530, TC-049537, TC-049541, TC-049550, TC-049557, TC-049561, TC-049570, TC-049577, TC-049581, TC-049614–TC-049625, TC-049627 | TC-049414: `stored credential POS Entry Mode value of '10'` |

Card Type to confirm: 041 (Certegy) sent; no LML code in Appendix E - 045 Generic check?.

### A.54 Lockheed Martin INS EBT (`lockheed_martin_ins_ebt`)

Authorizer code (Appendix C): 67 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-042156–TC-042158, TC-042160, TC-042161 | [TD-TC-042156.json](<../full_run Nov 30/lockheed_martin_ins_ebt/test_data/TD-TC-042156.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-042261–TC-042293, TC-042378–TC-042384, TC-042414, TC-042415 | [TD-TC-042261.json](<../full_run Nov 30/lockheed_martin_ins_ebt/test_data/TD-TC-042261.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-042050, TC-042056, TC-042057, TC-042065, TC-042087, TC-042093, TC-042094, TC-042102, TC-042123, TC-042130, TC-042138, TC-042162, TC-042169, TC-042177, TC-042195, TC-042202, TC-042210, TC-042228, TC-042235, TC-042243, TC-042261, TC-042268, TC-042276, TC-042294, TC-042301, TC-042309, TC-042457, TC-042459–TC-042466, TC-042468 | TC-042050: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-042458 | TC-042458: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.55 Maestro Direct Debit (`maestro_direct_debit`)

Authorizer code (Appendix C): 40 · Card Types sent: 011 (681) · 424 test cases, 730 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 9 | TC-028717, TC-028735, TC-028736, TC-028738, TC-028765, TC-028805, TC-028842, TC-028879, TC-028916 | [TD-TC-028717.step3.timeout-reversal.json](<../full_run Nov 30/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-028724, TC-028772, TC-028810, TC-028847, TC-028884, TC-028921 | [TD-TC-028724.step3.totals.json](<../full_run Nov 30/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-028693, TC-028700, TC-028701, TC-028707, TC-028712, TC-028740, TC-028747, TC-028748, TC-028754, TC-028759, TC-028781, TC-028789, TC-028800, TC-028818, TC-028826, TC-028837, TC-028855, TC-028863, TC-028874, TC-028892, TC-028900, TC-028911, TC-029051–TC-029056, TC-029058–TC-029066 | TC-028693: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 80 | TC-028592, TC-028595–TC-028597, TC-028610, TC-028613–TC-028615, TC-028628, TC-028631–TC-028633, TC-028645, TC-028648–TC-028650, TC-028662, TC-028665–TC-028667, TC-028679, TC-028682–TC-028684, TC-028688–TC-028691, TC-028714–TC-028721, TC-028723, TC-028724, TC-028762–TC-028769, TC-028771, TC-028772, TC-028802–TC-028807, TC-028809, TC-028810, TC-028839–TC-028844, TC-028846, TC-028847, TC-028876–TC-028881, TC-028883, TC-028884, TC-028913–TC-028918, TC-028920, TC-028921 | [TD-TC-028592.step2.timeout-reversal.json](<../full_run Nov 30/maestro_direct_debit/test_data/TD-TC-028592.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.56 Maestro Direct PINless POS Debit (`maestro_direct_pinless_debit`)

Authorizer code (Appendix C): 40 · Card Types sent: 001 (202), 020 (171) · 288 test cases, 392 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 288 | TC-029067–TC-029387 | [TD-TC-029067.json](<../full_run Nov 30/maestro_direct_pinless_debit/test_data/TD-TC-029067.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-029164–TC-029166, TC-029168, TC-029170, TC-029172 | [TD-TC-029164.json](<../full_run Nov 30/maestro_direct_pinless_debit/test_data/TD-TC-029164.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-029263–TC-029291, TC-029342–TC-029344 | [TD-TC-029263.json](<../full_run Nov 30/maestro_direct_pinless_debit/test_data/TD-TC-029263.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 64 | TC-029203–TC-029261, TC-029336–TC-029341, TC-029352, TC-029353, TC-029361, TC-029362, TC-029368, TC-029369, TC-029375, TC-029376 | [TD-TC-029203.json](<../full_run Nov 30/maestro_direct_pinless_debit/test_data/TD-TC-029203.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-029080, TC-029081, TC-029086–TC-029091, TC-029114, TC-029115, TC-029121–TC-029126, TC-029146, TC-029147, TC-029152–TC-029157, TC-029185, TC-029186, TC-029191–TC-029196, TC-029215, TC-029216, TC-029221–TC-029226, TC-029245, TC-029246, TC-029251–TC-029256, TC-029275, TC-029276, TC-029279–TC-029284, TC-029304, TC-029305, TC-029310–TC-029315 | [TD-TC-029080.step2.timeout-reversal.json](<../full_run Nov 30/maestro_direct_pinless_debit/test_data/TD-TC-029080.step2.timeout-reversal.json>): `1231` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-029080, TC-029081, TC-029086–TC-029092, TC-029114, TC-029115, TC-029121–TC-029127, TC-029146, TC-029147, TC-029152–TC-029158, TC-029185, TC-029186, TC-029191–TC-029197, TC-029304, TC-029305, TC-029310–TC-029316, TC-029323, TC-029327, TC-029331, TC-029334, TC-029346, TC-029378–TC-029384 | [TD-TC-029080.step1.purchase.json](<../full_run Nov 30/maestro_direct_pinless_debit/test_data/TD-TC-029080.step1.purchase.json>): `1231` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-029068, TC-029074, TC-029075, TC-029079, TC-029082, TC-029102, TC-029108, TC-029109, TC-029113, TC-029116, TC-029134, TC-029141, TC-029148, TC-029173, TC-029180, TC-029187, TC-029203, TC-029210, TC-029217, TC-029233, TC-029240, TC-029247, TC-029263, TC-029270, TC-029277, TC-029292, TC-029299, TC-029306, TC-029378–TC-029384, TC-029387 | TC-029068: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-029086, TC-029089–TC-029091, TC-029121, TC-029124–TC-029126, TC-029152, TC-029155–TC-029157, TC-029170, TC-029191, TC-029194–TC-029196, TC-029221, TC-029224–TC-029226, TC-029251, TC-029254–TC-029256, TC-029279, TC-029282–TC-029284, TC-029310, TC-029313–TC-029315 | [TD-TC-029086.step2.timeout-reversal.json](<../full_run Nov 30/maestro_direct_pinless_debit/test_data/TD-TC-029086.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.57 MasterCard Credit (`mastercard_credit`)

Authorizer code (Appendix C): 03 · Card Types sent: 020 (1363) · 839 test cases, 1,440 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 10 | TC-009226, TC-009250, TC-009276, TC-009297, TC-009318, TC-009339, TC-009360, TC-009381, TC-009395, TC-009424 | [TD-TC-009226.step3.totals.json](<../full_run Nov 30/mastercard_credit/test_data/TD-TC-009226.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 4 | TC-009723, TC-009724, TC-009730, TC-009731 | [TD-TC-009723.json](<../full_run Nov 30/mastercard_credit/test_data/TD-TC-009723.json>): `1030` → `A value that meets: AN, variable length 51.` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-009723 | [TD-TC-009723.json](<../full_run Nov 30/mastercard_credit/test_data/TD-TC-009723.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-13 | Approved Purchase / Authorization Only step accepts several Response Codes | Low | 9 | TC-009399–TC-009407 | TC-009399: `any of 0, 1, 2` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 95 | TC-008854, TC-008860, TC-008861, TC-008866, TC-008876, TC-008877, TC-008881, TC-008897, TC-008903, TC-008904, TC-008909, TC-008920, TC-008921, TC-008925, TC-008940, TC-008947, TC-008963, TC-008964, TC-008968, TC-008980, TC-008987, TC-009003, TC-009004, TC-009008, TC-009019, TC-009026, TC-009042, TC-009043, TC-009047, TC-009059, TC-009066, TC-009081, TC-009082, TC-009086, TC-009098, TC-009099, TC-009106, TC-009121, TC-009122, TC-009126, TC-009139, TC-009146, TC-009161, TC-009162, TC-009166, TC-009219, TC-009220, TC-009243, TC-009244, TC-009271, TC-009272, TC-009292, TC-009293, TC-009313, TC-009314, TC-009334, TC-009335, TC-009355, TC-009356, TC-009376, TC-009377, TC-009399–TC-009407, TC-009627, TC-009628, TC-009639, TC-009640, TC-009655, TC-009656, TC-009665, TC-009666, TC-009675, TC-009676, TC-009680, TC-009686, TC-009717, TC-009718, TC-009720–TC-009732 | TC-008854: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 84 | TC-009214–TC-009218, TC-009221, TC-009222, TC-009226, TC-009238–TC-009242, TC-009245, TC-009246, TC-009250, TC-009256, TC-009258, TC-009266–TC-009270, TC-009276, TC-009287–TC-009291, TC-009297, TC-009308–TC-009312, TC-009318, TC-009329–TC-009333, TC-009339, TC-009350–TC-009354, TC-009360, TC-009371–TC-009375, TC-009381, TC-009391, TC-009395, TC-009420, TC-009424, TC-009623–TC-009626, TC-009629, TC-009630, TC-009635–TC-009638, TC-009641, TC-009642, TC-009646, TC-009648, TC-009651–TC-009654, TC-009661–TC-009664, TC-009671–TC-009674 | [TD-TC-009214.step2.completion.json](<../full_run Nov 30/mastercard_credit/test_data/TD-TC-009214.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |
| DF-19 | Subsequent Credential on File transaction without Table 049 sub-table 02 (Transaction Initiation Indicator) | Medium | 1 | TC-009135 | [TD-TC-009135.json](<../full_run Nov 30/mastercard_credit/test_data/TD-TC-009135.json>): `Table 049 = 071Y - no sub-table 02` → `049/02 = C (cardholder-initiated) or M (merchant-initiated)` |

### A.58 MasterCard Fleet (`mastercard_fleet`)

Authorizer code (Appendix C): - (Appendix E 080) · Card Types sent: 080 (807) · 559 test cases, 851 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-013643, TC-013659, TC-013675, TC-013688, TC-013701, TC-013714, TC-013727, TC-013740 | [TD-TC-013643.step3.totals.json](<../full_run Nov 30/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 45 | TC-013508–TC-013511, TC-013516–TC-013523, TC-013542–TC-013545, TC-013550–TC-013557, TC-013565, TC-013577–TC-013580, TC-013583–TC-013590, TC-013697, TC-013698, TC-013710, TC-013711, TC-013723, TC-013724, TC-013791, TC-013794 | [TD-TC-013508.step2.reversal.json](<../full_run Nov 30/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json>): `0927` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 2 | TC-013902, TC-013903 | [TD-TC-013902.json](<../full_run Nov 30/mastercard_fleet/test_data/TD-TC-013902.json>): `0728` → `A value that meets: AN, variable length 51.` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-013882 | [TD-TC-013882.json](<../full_run Nov 30/mastercard_fleet/test_data/TD-TC-013882.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 55 | TC-013349, TC-013355, TC-013356, TC-013359, TC-013386, TC-013392, TC-013393, TC-013396, TC-013422, TC-013424, TC-013430, TC-013431, TC-013459, TC-013460, TC-013462, TC-013464, TC-013470, TC-013471, TC-013497, TC-013503, TC-013504, TC-013531, TC-013537, TC-013538, TC-013565, TC-013566, TC-013572, TC-013573, TC-013599, TC-013605, TC-013606, TC-013664, TC-013876–TC-013897, TC-013899–TC-013904 | TC-013349: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 4 | TC-013461, TC-013910, TC-013924, TC-013935 | [TD-TC-013461.json](<../full_run Nov 30/mastercard_fleet/test_data/TD-TC-013461.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 75 | TC-013636–TC-013643, TC-013652–TC-013659, TC-013664, TC-013665, TC-013670–TC-013675, TC-013683–TC-013688, TC-013696–TC-013701, TC-013709–TC-013714, TC-013722–TC-013727, TC-013735–TC-013740, TC-013840–TC-013844, TC-013848–TC-013852, TC-013854, TC-013855, TC-013858–TC-013860, TC-013864–TC-013866, TC-013870–TC-013872 | [TD-TC-013636.step2.completion.json](<../full_run Nov 30/mastercard_fleet/test_data/TD-TC-013636.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.59 Moneris (Canada) Credit (`moneris_canada_credit`)

Authorizer code (Appendix C): 11 · Card Types sent: 020 (790) · 476 test cases, 836 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-017050, TC-017071, TC-017092, TC-017113, TC-017134, TC-017149 | [TD-TC-017050.step3.totals.json](<../full_run Nov 30/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 196 | TC-016817, TC-016832–TC-016835, TC-016841–TC-016843, TC-016845–TC-016851, TC-016873–TC-016876, TC-016881–TC-016883, TC-016885–TC-016891, TC-016912–TC-016915, TC-016921–TC-016923, TC-016925–TC-016931, TC-016952–TC-016955, TC-016960–TC-016962, TC-016964–TC-016970, TC-016991–TC-016994, TC-016999–TC-017001, TC-017003–TC-017009, TC-017016, TC-017018–TC-017021, TC-017023–TC-017028, TC-017032, TC-017035, TC-017036, TC-017039, TC-017041, TC-017042, TC-017045, TC-017047–TC-017049, TC-017056, TC-017057, TC-017060, TC-017062, TC-017063, TC-017066, TC-017068–TC-017070, TC-017077, TC-017078, TC-017081, TC-017083, TC-017084, TC-017087, TC-017089–TC-017091, TC-017098, TC-017099, TC-017102, TC-017104, TC-017105, TC-017108, TC-017110–TC-017112, TC-017119, TC-017120, TC-017123, TC-017125, TC-017126, TC-017129, TC-017131–TC-017133, TC-017140, TC-017141, TC-017144, TC-017146–TC-017148, TC-017159–TC-017163, TC-017167, TC-017169–TC-017173, TC-017178–TC-017182, TC-017187–TC-017191, TC-017196–TC-017200, TC-017245, TC-017248, TC-017251, TC-017254, TC-017257, TC-017275–TC-017277, TC-017280–TC-017282, TC-017285–TC-017287, TC-017289, TC-017292, TC-017294, TC-017297, TC-017299, TC-017302, TC-017304, TC-017307, TC-017309, TC-017312, TC-017314, TC-017317, TC-017319, TC-017322–TC-017324, TC-017327–TC-017329, TC-017332–TC-017334 | [TD-TC-016817.step2.reversal.json](<../full_run Nov 30/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json>): `0629` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 262 | TC-016817–TC-016854, TC-016857–TC-016894, TC-016897, TC-016977–TC-017012, TC-017015, TC-017032–TC-017051, TC-017055–TC-017072, TC-017118–TC-017135, TC-017154, TC-017155, TC-017157–TC-017164, TC-017167–TC-017174, TC-017195–TC-017201, TC-017204, TC-017205, TC-017208, TC-017209, TC-017220, TC-017221, TC-017224, TC-017226, TC-017232, TC-017234, TC-017236, TC-017242, TC-017244, TC-017245, TC-017247, TC-017248, TC-017256, TC-017257, TC-017259, TC-017261, TC-017267, TC-017269, TC-017270, TC-017273–TC-017277, TC-017279–TC-017282, TC-017284–TC-017287, TC-017289–TC-017299, TC-017301–TC-017309, TC-017311–TC-017319, TC-017321–TC-017336, TC-017338, TC-017339, TC-017341, TC-017342, TC-017346 | [TD-TC-016817.step1.purchase.json](<../full_run Nov 30/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json>): `0629` → `A value that meets: AN, variable length 51.` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 5 | TC-017336, TC-017338, TC-017339, TC-017342, TC-017346 | [TD-TC-017336.json](<../full_run Nov 30/moneris_canada_credit/test_data/TD-TC-017336.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 55 | TC-016818, TC-016826, TC-016836, TC-016843, TC-016844, TC-016848, TC-016859, TC-016867, TC-016877, TC-016883, TC-016884, TC-016888, TC-016898, TC-016906, TC-016916, TC-016923, TC-016924, TC-016928, TC-016938, TC-016946, TC-016956, TC-016962, TC-016963, TC-016967, TC-016977, TC-016985, TC-016995, TC-017001, TC-017002, TC-017006, TC-017045, TC-017046, TC-017066, TC-017067, TC-017087, TC-017088, TC-017108, TC-017109, TC-017129, TC-017130, TC-017297, TC-017298, TC-017307, TC-017308, TC-017317, TC-017318, TC-017336–TC-017346 | TC-016818: `stored credential POS Entry Mode value of '10'` |
| DF-16 | Test data does not meet the test case's own rule check | Low | 13 | TC-016844, TC-016884, TC-016924, TC-016963, TC-017002, TC-017046, TC-017067, TC-017088, TC-017109, TC-017130, TC-017298, TC-017308, TC-017318 | [TD-TC-016844.step2.split-tender.json](<../full_run Nov 30/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json>): `Account Number step 2 '5533053771255365' vs step 1` → `Correct the test data (or the rule check) so that the assertion holds.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 46 | TC-017033, TC-017040–TC-017044, TC-017050, TC-017061–TC-017065, TC-017071, TC-017082–TC-017086, TC-017092, TC-017103–TC-017107, TC-017113, TC-017124–TC-017128, TC-017134, TC-017145, TC-017149, TC-017290, TC-017293–TC-017296, TC-017303–TC-017306, TC-017313–TC-017316 | [TD-TC-017033.step2.completion.json](<../full_run Nov 30/moneris_canada_credit/test_data/TD-TC-017033.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.60 NetSpend Stored Value (`netspend_stored_value`)

Authorizer code (Appendix C): 22 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-021097, TC-021098, TC-021114, TC-021115, TC-021132, TC-021133, TC-021148, TC-021149, TC-021164, TC-021165, TC-021180, TC-021181, TC-021196, TC-021197, TC-021212, TC-021213, TC-021243, TC-021283, TC-021319, TC-021357, TC-021390, TC-021423, TC-021455, TC-021489, TC-021498, TC-021502, TC-021506, TC-021509, TC-021512, TC-021515, TC-021518, TC-021521, TC-021524, TC-021528, TC-021532, TC-021535, TC-021538, TC-021541, TC-021544, TC-021547, TC-021550, TC-021555, TC-021558, TC-021561, TC-021564, TC-021567, TC-021570, TC-021575, TC-021578, TC-021581, TC-021584, TC-021587, TC-021590, TC-021595, TC-021598, TC-021601, TC-021604, TC-021607, TC-021610, TC-021615, TC-021618, TC-021621, TC-021624, TC-021627, TC-021630, TC-021635, TC-021638, TC-021641, TC-021644, TC-021647 | [TD-TC-021097.step3.totals.json](<../full_run Nov 30/netspend_stored_value/test_data/TD-TC-021097.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-021327, TC-021328, TC-021331 | [TD-TC-021327.json](<../full_run Nov 30/netspend_stored_value/test_data/TD-TC-021327.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-021183–TC-021197, TC-021431–TC-021463, TC-021517, TC-021518, TC-021543, TC-021544, TC-021563, TC-021564, TC-021583, TC-021584, TC-021603, TC-021604, TC-021623, TC-021624, TC-021643, TC-021644, TC-021709 | [TD-TC-021183.json](<../full_run Nov 30/netspend_stored_value/test_data/TD-TC-021183.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-021097, TC-021098, TC-021114, TC-021115, TC-021132, TC-021133, TC-021148, TC-021149, TC-021164, TC-021165, TC-021180, TC-021181, TC-021196, TC-021197, TC-021212, TC-021213, TC-021243, TC-021283, TC-021319, TC-021357, TC-021390, TC-021423, TC-021455, TC-021489 | [TD-TC-021097.step3.totals.json](<../full_run Nov 30/netspend_stored_value/test_data/TD-TC-021097.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-021152–TC-021155, TC-021157–TC-021164, TC-021168–TC-021171, TC-021173–TC-021180, TC-021184–TC-021187, TC-021189–TC-021196, TC-021376, TC-021377, TC-021382, TC-021384, TC-021385, TC-021388, TC-021389, TC-021409, TC-021410, TC-021415, TC-021417, TC-021418, TC-021421, TC-021422, TC-021442, TC-021443, TC-021447, TC-021449, TC-021450, TC-021453, TC-021454, TC-021672, TC-021674 | [TD-TC-021152.step2.reversal.json](<../full_run Nov 30/netspend_stored_value/test_data/TD-TC-021152.step2.reversal.json>): `0331` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-021216, TC-021222, TC-021223, TC-021231, TC-021255, TC-021261, TC-021262, TC-021270, TC-021294, TC-021301, TC-021309, TC-021332, TC-021339, TC-021347, TC-021365, TC-021372, TC-021380, TC-021398, TC-021405, TC-021413, TC-021431, TC-021438, TC-021446, TC-021464, TC-021471, TC-021479, TC-021707–TC-021715, TC-021717–TC-021719 | TC-021216: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-021234–TC-021240, TC-021243, TC-021274–TC-021280, TC-021283, TC-021293, TC-021312–TC-021316, TC-021319, TC-021350–TC-021354, TC-021357, TC-021383–TC-021387, TC-021390, TC-021416–TC-021420, TC-021423, TC-021448–TC-021452, TC-021455, TC-021482–TC-021486, TC-021489 | [TD-TC-021234.step2.completion.json](<../full_run Nov 30/netspend_stored_value/test_data/TD-TC-021234.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.61 Nevada EBT (`nevada_ebt`)

Authorizer code (Appendix C): 74 (eWIC) · Card Types sent: 073 (542) · 372 test cases, 593 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-02 | eWIC BRs (Nevada, Kentucky, ACS WIC) send the EBT food stamp Card Type 073 instead of the eWIC Card Type 086 | High | 369 | TC-044691–TC-045117, TC-045122, TC-045124 | [TD-TC-044691.json](<../full_run Nov 30/nevada_ebt/test_data/TD-TC-044691.json>): `073` → `086 (eWIC)` |
| DF-05 | Totals Request uses the Card Label of another program | Medium | 24 | TC-044710, TC-044739, TC-044765, TC-044796, TC-044820, TC-044844, TC-044867, TC-044892, TC-044912, TC-044931, TC-044950, TC-044966, TC-044982, TC-044998, TC-045014, TC-045030, TC-045035, TC-045039, TC-045043, TC-045046, TC-045049, TC-045052, TC-045055, TC-045058 | [TD-TC-044710.step2.totals.json](<../full_run Nov 30/nevada_ebt/test_data/TD-TC-044710.step2.totals.json>): `EF` → `EWIC` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-044771–TC-044773, TC-044776, TC-044777 | [TD-TC-044771.json](<../full_run Nov 30/nevada_ebt/test_data/TD-TC-044771.json>): `expected approved` → `not supported for this card program (ATL105 10.5.5.1/10.5.5.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 36 | TC-044850–TC-044873, TC-045002–TC-045016, TC-045054, TC-045055 | [TD-TC-044850.json](<../full_run Nov 30/nevada_ebt/test_data/TD-TC-044850.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-044912, TC-044931, TC-044950, TC-044966, TC-044982, TC-044998, TC-045014, TC-045030 | [TD-TC-044912.step3.totals.json](<../full_run Nov 30/nevada_ebt/test_data/TD-TC-044912.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-044692, TC-044698, TC-044699, TC-044705, TC-044720, TC-044726, TC-044727, TC-044733, TC-044747, TC-044754, TC-044760, TC-044778, TC-044785, TC-044791, TC-044802, TC-044809, TC-044815, TC-044826, TC-044833, TC-044839, TC-044850, TC-044857, TC-044863, TC-044874, TC-044881, TC-044887, TC-045111, TC-045112, TC-045114–TC-045122, TC-045124 | TC-044692: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 45 | TC-044904–TC-044909, TC-044912, TC-044923–TC-044928, TC-044931, TC-044937, TC-044944–TC-044947, TC-044950, TC-044960–TC-044963, TC-044966, TC-044976–TC-044979, TC-044982, TC-044992–TC-044995, TC-044998, TC-045008–TC-045011, TC-045014, TC-045024–TC-045027, TC-045030 | [TD-TC-044904.step2.completion.json](<../full_run Nov 30/nevada_ebt/test_data/TD-TC-044904.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.62 Northeast Coalition of States EBT (`northeast_coalition_of_states_ebt`)

Authorizer code (Appendix C): 64 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-040896–TC-040898, TC-040900, TC-040901 | [TD-TC-040896.json](<../full_run Nov 30/northeast_coalition_of_states_ebt/test_data/TD-TC-040896.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-041001–TC-041033, TC-041118–TC-041124, TC-041154, TC-041155 | [TD-TC-041001.json](<../full_run Nov 30/northeast_coalition_of_states_ebt/test_data/TD-TC-041001.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-040790, TC-040796, TC-040797, TC-040805, TC-040827, TC-040833, TC-040834, TC-040842, TC-040863, TC-040870, TC-040878, TC-040902, TC-040909, TC-040917, TC-040935, TC-040942, TC-040950, TC-040968, TC-040975, TC-040983, TC-041001, TC-041008, TC-041016, TC-041034, TC-041041, TC-041049, TC-041197, TC-041199–TC-041206, TC-041208 | TC-040790: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-041198 | TC-041198: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.63 NYCE Debit (`nyce_debit`)

Authorizer code (Appendix C): 28 · Card Types sent: 011 (665) · 412 test cases, 714 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 9 | TC-023122, TC-023140, TC-023141, TC-023143, TC-023168, TC-023206, TC-023241, TC-023276, TC-023311 | [TD-TC-023122.step3.timeout-reversal.json](<../full_run Nov 30/nyce_debit/test_data/TD-TC-023122.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-023129, TC-023175, TC-023211, TC-023246, TC-023281, TC-023316 | [TD-TC-023129.step3.totals.json](<../full_run Nov 30/nyce_debit/test_data/TD-TC-023129.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-023100, TC-023107, TC-023108, TC-023118, TC-023145, TC-023152, TC-023153, TC-023163, TC-023184, TC-023192, TC-023202, TC-023219, TC-023227, TC-023237, TC-023254, TC-023262, TC-023272, TC-023289, TC-023297, TC-023307, TC-023445–TC-023450, TC-023452–TC-023460 | TC-023100: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 78 | TC-023001, TC-023004–TC-023006, TC-023019, TC-023022–TC-023024, TC-023037, TC-023040–TC-023042, TC-023054, TC-023057–TC-023059, TC-023071, TC-023074–TC-023076, TC-023088, TC-023091–TC-023093, TC-023097, TC-023098, TC-023119–TC-023126, TC-023128, TC-023129, TC-023165–TC-023172, TC-023174, TC-023175, TC-023203–TC-023208, TC-023210, TC-023211, TC-023238–TC-023243, TC-023245, TC-023246, TC-023273–TC-023278, TC-023280, TC-023281, TC-023308–TC-023313, TC-023315, TC-023316 | [TD-TC-023001.step2.timeout-reversal.json](<../full_run Nov 30/nyce_debit/test_data/TD-TC-023001.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.64 NYCE PINless POS Debit (`nyce_pinless_debit`)

Authorizer code (Appendix C): 28 · Card Types sent: 001 (194), 020 (171) · 280 test cases, 384 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 280 | TC-023461–TC-023767 | [TD-TC-023461.json](<../full_run Nov 30/nyce_pinless_debit/test_data/TD-TC-023461.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-023552–TC-023554, TC-023556, TC-023558, TC-023560 | [TD-TC-023552.json](<../full_run Nov 30/nyce_pinless_debit/test_data/TD-TC-023552.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 28 | TC-023645–TC-023673, TC-023722–TC-023724 | [TD-TC-023645.json](<../full_run Nov 30/nyce_pinless_debit/test_data/TD-TC-023645.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-023589–TC-023643, TC-023716–TC-023721, TC-023732, TC-023733, TC-023741, TC-023742, TC-023748, TC-023749, TC-023755, TC-023756 | [TD-TC-023589.json](<../full_run Nov 30/nyce_pinless_debit/test_data/TD-TC-023589.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-023473, TC-023474, TC-023478–TC-023483, TC-023505, TC-023506, TC-023511–TC-023516, TC-023535, TC-023536, TC-023540–TC-023545, TC-023572, TC-023573, TC-023577–TC-023582, TC-023600, TC-023601, TC-023605–TC-023610, TC-023628, TC-023629, TC-023633–TC-023638, TC-023656, TC-023657, TC-023660–TC-023665, TC-023685, TC-023686, TC-023690–TC-023695 | [TD-TC-023473.step2.timeout-reversal.json](<../full_run Nov 30/nyce_pinless_debit/test_data/TD-TC-023473.step2.timeout-reversal.json>): `0432` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-023473, TC-023474, TC-023478–TC-023484, TC-023505, TC-023506, TC-023511–TC-023517, TC-023535, TC-023536, TC-023540–TC-023546, TC-023572, TC-023573, TC-023577–TC-023583, TC-023685, TC-023686, TC-023690–TC-023696, TC-023703, TC-023707, TC-023711, TC-023714, TC-023726, TC-023758–TC-023764 | [TD-TC-023473.step1.purchase.json](<../full_run Nov 30/nyce_pinless_debit/test_data/TD-TC-023473.step1.purchase.json>): `0432` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-023462, TC-023468, TC-023469, TC-023475, TC-023494, TC-023500, TC-023501, TC-023507, TC-023524, TC-023531, TC-023537, TC-023561, TC-023568, TC-023574, TC-023589, TC-023596, TC-023602, TC-023617, TC-023624, TC-023630, TC-023645, TC-023652, TC-023658, TC-023674, TC-023681, TC-023687, TC-023758–TC-023764, TC-023767 | TC-023462: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-023478, TC-023481–TC-023483, TC-023511, TC-023514–TC-023516, TC-023540, TC-023543–TC-023545, TC-023558, TC-023577, TC-023580–TC-023582, TC-023605, TC-023608–TC-023610, TC-023633, TC-023636–TC-023638, TC-023660, TC-023663–TC-023665, TC-023690, TC-023693–TC-023695 | [TD-TC-023478.step2.timeout-reversal.json](<../full_run Nov 30/nyce_pinless_debit/test_data/TD-TC-023478.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.65 Optis (Omaha) Cycle Debit (`optis_omaha_cycle_debit`)

Authorizer code (Appendix C): 88 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-048892, TC-048904, TC-048905, TC-048907, TC-048931, TC-048966, TC-049001 | [TD-TC-048892.step3.timeout-reversal.json](<../full_run Nov 30/optis_omaha_cycle_debit/test_data/TD-TC-048892.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-048897, TC-048936, TC-048971, TC-049006 | [TD-TC-048897.step3.totals.json](<../full_run Nov 30/optis_omaha_cycle_debit/test_data/TD-TC-048897.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-049101 | [TD-TC-049101.json](<../full_run Nov 30/optis_omaha_cycle_debit/test_data/TD-TC-049101.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-048869, TC-048877, TC-048887, TC-048908, TC-048916, TC-048926, TC-048943, TC-048951, TC-048961, TC-048978, TC-048986, TC-048996, TC-049100–TC-049106 | TC-048869: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-048803, TC-048806–TC-048808, TC-048821, TC-048824–TC-048826, TC-048839, TC-048842–TC-048844, TC-048857, TC-048860–TC-048862, TC-048867, TC-048868, TC-048889–TC-048894, TC-048896, TC-048897, TC-048928–TC-048933, TC-048935, TC-048936, TC-048963–TC-048968, TC-048970, TC-048971, TC-048998–TC-049003, TC-049005, TC-049006 | [TD-TC-048803.step2.timeout-reversal.json](<../full_run Nov 30/optis_omaha_cycle_debit/test_data/TD-TC-048803.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.66 Optis (Omaha) Cycle PINless POS Debit (`optis_omaha_cycle_pinless_debit`)

Authorizer code (Appendix C): 88 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-049107–TC-049412 | [TD-TC-049107.json](<../full_run Nov 30/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049107.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-049198–TC-049200, TC-049202, TC-049204, TC-049206 | [TD-TC-049198.json](<../full_run Nov 30/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049198.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-049291–TC-049318, TC-049367–TC-049369 | [TD-TC-049291.json](<../full_run Nov 30/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049291.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-049235–TC-049289, TC-049361–TC-049366, TC-049377, TC-049378, TC-049386, TC-049387, TC-049393, TC-049394, TC-049400, TC-049401 | [TD-TC-049235.json](<../full_run Nov 30/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049235.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-049119, TC-049120, TC-049124–TC-049129, TC-049151, TC-049152, TC-049157–TC-049162, TC-049181, TC-049182, TC-049186–TC-049191, TC-049218, TC-049219, TC-049223–TC-049228, TC-049246, TC-049247, TC-049251–TC-049256, TC-049274, TC-049275, TC-049279–TC-049284, TC-049302, TC-049303, TC-049306–TC-049311, TC-049330, TC-049331, TC-049335–TC-049340 | [TD-TC-049119.step2.timeout-reversal.json](<../full_run Nov 30/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049119.step2.timeout-reversal.json>): `1228` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-049119, TC-049120, TC-049124–TC-049130, TC-049151, TC-049152, TC-049157–TC-049163, TC-049181, TC-049182, TC-049186–TC-049192, TC-049218, TC-049219, TC-049223–TC-049229, TC-049330, TC-049331, TC-049335–TC-049341, TC-049348, TC-049352, TC-049356, TC-049359, TC-049371, TC-049403–TC-049409 | [TD-TC-049119.step1.purchase.json](<../full_run Nov 30/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049119.step1.purchase.json>): `1228` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-049108, TC-049114, TC-049115, TC-049121, TC-049140, TC-049146, TC-049147, TC-049153, TC-049170, TC-049177, TC-049183, TC-049207, TC-049214, TC-049220, TC-049235, TC-049242, TC-049248, TC-049263, TC-049270, TC-049276, TC-049291, TC-049298, TC-049304, TC-049319, TC-049326, TC-049332, TC-049403–TC-049409, TC-049412 | TC-049108: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-049124, TC-049127–TC-049129, TC-049157, TC-049160–TC-049162, TC-049186, TC-049189–TC-049191, TC-049204, TC-049223, TC-049226–TC-049228, TC-049251, TC-049254–TC-049256, TC-049279, TC-049282–TC-049284, TC-049306, TC-049309–TC-049311, TC-049335, TC-049338–TC-049340 | [TD-TC-049124.step2.timeout-reversal.json](<../full_run Nov 30/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049124.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.67 Optum Proprietary (`optum_proprietary`)

Authorizer code (Appendix C): 98 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-052127–TC-052155, TC-052202–TC-052214, TC-052269–TC-052279, TC-052307–TC-052313, TC-052352–TC-052358, TC-052385, TC-052386, TC-052427 | [TD-TC-052127.json](<../full_run Nov 30/optum_proprietary/test_data/TD-TC-052127.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-052225, TC-052238, TC-052251, TC-052264, TC-052277, TC-052289, TC-052298, TC-052311 | [TD-TC-052225.step3.totals.json](<../full_run Nov 30/optum_proprietary/test_data/TD-TC-052225.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-052429 | [TD-TC-052429.json](<../full_run Nov 30/optum_proprietary/test_data/TD-TC-052429.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-052004, TC-052010, TC-052018, TC-052036, TC-052042, TC-052050, TC-052066, TC-052072, TC-052080, TC-052096, TC-052102, TC-052110, TC-052126, TC-052132, TC-052140, TC-052156, TC-052162, TC-052170, TC-052427–TC-052430 | TC-052004: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-052034, TC-052434, TC-052440 | [TD-TC-052034.json](<../full_run Nov 30/optum_proprietary/test_data/TD-TC-052034.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-052216, TC-052220–TC-052225, TC-052233–TC-052238, TC-052246–TC-052251, TC-052259–TC-052264, TC-052272–TC-052277, TC-052284–TC-052289, TC-052297, TC-052298, TC-052310, TC-052311 | [TD-TC-052216.step2.completion.json](<../full_run Nov 30/optum_proprietary/test_data/TD-TC-052216.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; no Optum code in Appendix E - 056 Generic proprietary?.

### A.68 PayPoint Check (`paypoint_check`)

Authorizer code (Appendix C): 47 · Card Types sent: 041 (173) · 177 test cases, 185 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 8 | TC-033184–TC-033187, TC-033189, TC-033191, TC-033192, TC-033194 | [TD-TC-033184.json](<../full_run Nov 30/paypoint_check/test_data/TD-TC-033184.json>): `expected approved` → `not supported for this card program (ATL105 10.8.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 15 | TC-033256–TC-033275 | [TD-TC-033256.json](<../full_run Nov 30/paypoint_check/test_data/TD-TC-033256.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 36 | TC-033120, TC-033126, TC-033127, TC-033131, TC-033143, TC-033149, TC-033150, TC-033154, TC-033164, TC-033171, TC-033175, TC-033195, TC-033202, TC-033206, TC-033215, TC-033222, TC-033227, TC-033229, TC-033236, TC-033243, TC-033247, TC-033256, TC-033263, TC-033267, TC-033276, TC-033283, TC-033287, TC-033320–TC-033331, TC-033333 | TC-033120: `stored credential POS Entry Mode value of '10'` |

Card Type to confirm: 041 (Certegy) sent; no PayPoint check code in Appendix E - 045 Generic check?.

### A.69 PayPoint Stored Value (`paypoint_stored_value`)

Authorizer code (Appendix C): 46 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-032496, TC-032497, TC-032513, TC-032514, TC-032531, TC-032532, TC-032547, TC-032548, TC-032563, TC-032564, TC-032579, TC-032580, TC-032595, TC-032596, TC-032611, TC-032612, TC-032642, TC-032682, TC-032718, TC-032756, TC-032789, TC-032822, TC-032854, TC-032888, TC-032897, TC-032901, TC-032905, TC-032908, TC-032911, TC-032914, TC-032917, TC-032920, TC-032923, TC-032927, TC-032931, TC-032934, TC-032937, TC-032940, TC-032943, TC-032946, TC-032949, TC-032954, TC-032957, TC-032960, TC-032963, TC-032966, TC-032969, TC-032974, TC-032977, TC-032980, TC-032983, TC-032986, TC-032989, TC-032994, TC-032997, TC-033000, TC-033003, TC-033006, TC-033009, TC-033014, TC-033017, TC-033020, TC-033023, TC-033026, TC-033029, TC-033034, TC-033037, TC-033040, TC-033043, TC-033046 | [TD-TC-032496.step3.totals.json](<../full_run Nov 30/paypoint_stored_value/test_data/TD-TC-032496.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-032726, TC-032727, TC-032730 | [TD-TC-032726.json](<../full_run Nov 30/paypoint_stored_value/test_data/TD-TC-032726.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-032582–TC-032596, TC-032830–TC-032862, TC-032916, TC-032917, TC-032942, TC-032943, TC-032962, TC-032963, TC-032982, TC-032983, TC-033002, TC-033003, TC-033022, TC-033023, TC-033042, TC-033043, TC-033108 | [TD-TC-032582.json](<../full_run Nov 30/paypoint_stored_value/test_data/TD-TC-032582.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-032496, TC-032497, TC-032513, TC-032514, TC-032531, TC-032532, TC-032547, TC-032548, TC-032563, TC-032564, TC-032579, TC-032580, TC-032595, TC-032596, TC-032611, TC-032612, TC-032642, TC-032682, TC-032718, TC-032756, TC-032789, TC-032822, TC-032854, TC-032888 | [TD-TC-032496.step3.totals.json](<../full_run Nov 30/paypoint_stored_value/test_data/TD-TC-032496.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-032551–TC-032554, TC-032556–TC-032563, TC-032567–TC-032570, TC-032572–TC-032579, TC-032583–TC-032586, TC-032588–TC-032595, TC-032775, TC-032776, TC-032781, TC-032783, TC-032784, TC-032787, TC-032788, TC-032808, TC-032809, TC-032814, TC-032816, TC-032817, TC-032820, TC-032821, TC-032841, TC-032842, TC-032846, TC-032848, TC-032849, TC-032852, TC-032853, TC-033071, TC-033073 | [TD-TC-032551.step2.reversal.json](<../full_run Nov 30/paypoint_stored_value/test_data/TD-TC-032551.step2.reversal.json>): `0828` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-032615, TC-032621, TC-032622, TC-032630, TC-032654, TC-032660, TC-032661, TC-032669, TC-032693, TC-032700, TC-032708, TC-032731, TC-032738, TC-032746, TC-032764, TC-032771, TC-032779, TC-032797, TC-032804, TC-032812, TC-032830, TC-032837, TC-032845, TC-032863, TC-032870, TC-032878, TC-033106–TC-033114, TC-033116–TC-033118 | TC-032615: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-032633–TC-032639, TC-032642, TC-032673–TC-032679, TC-032682, TC-032692, TC-032711–TC-032715, TC-032718, TC-032749–TC-032753, TC-032756, TC-032782–TC-032786, TC-032789, TC-032815–TC-032819, TC-032822, TC-032847–TC-032851, TC-032854, TC-032881–TC-032885, TC-032888 | [TD-TC-032633.step2.completion.json](<../full_run Nov 30/paypoint_stored_value/test_data/TD-TC-032633.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.70 PULSE Debit (`pulse_debit`)

Authorizer code (Appendix C): 06 · Card Types sent: 011 (665) · 412 test cases, 714 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 9 | TC-014928, TC-014946, TC-014947, TC-014949, TC-014974, TC-015012, TC-015047, TC-015082, TC-015117 | [TD-TC-014928.step3.timeout-reversal.json](<../full_run Nov 30/pulse_debit/test_data/TD-TC-014928.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-014935, TC-014981, TC-015017, TC-015052, TC-015087, TC-015122 | [TD-TC-014935.step3.totals.json](<../full_run Nov 30/pulse_debit/test_data/TD-TC-014935.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-014906, TC-014913, TC-014914, TC-014924, TC-014951, TC-014958, TC-014959, TC-014969, TC-014990, TC-014998, TC-015008, TC-015025, TC-015033, TC-015043, TC-015060, TC-015068, TC-015078, TC-015095, TC-015103, TC-015113, TC-015251–TC-015256, TC-015258–TC-015266 | TC-014906: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 78 | TC-014807, TC-014810–TC-014812, TC-014825, TC-014828–TC-014830, TC-014843, TC-014846–TC-014848, TC-014860, TC-014863–TC-014865, TC-014877, TC-014880–TC-014882, TC-014894, TC-014897–TC-014899, TC-014903, TC-014904, TC-014925–TC-014932, TC-014934, TC-014935, TC-014971–TC-014978, TC-014980, TC-014981, TC-015009–TC-015014, TC-015016, TC-015017, TC-015044–TC-015049, TC-015051, TC-015052, TC-015079–TC-015084, TC-015086, TC-015087, TC-015114–TC-015119, TC-015121, TC-015122 | [TD-TC-014807.step2.timeout-reversal.json](<../full_run Nov 30/pulse_debit/test_data/TD-TC-014807.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.71 PULSE PINless POS Debit (`pulse_pinless_debit`)

Authorizer code (Appendix C): 06 · Card Types sent: 001 (194), 020 (171) · 280 test cases, 384 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 280 | TC-015267–TC-015573 | [TD-TC-015267.json](<../full_run Nov 30/pulse_pinless_debit/test_data/TD-TC-015267.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-015358–TC-015360, TC-015362, TC-015364, TC-015366 | [TD-TC-015358.json](<../full_run Nov 30/pulse_pinless_debit/test_data/TD-TC-015358.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 28 | TC-015451–TC-015479, TC-015528–TC-015530 | [TD-TC-015451.json](<../full_run Nov 30/pulse_pinless_debit/test_data/TD-TC-015451.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-015395–TC-015449, TC-015522–TC-015527, TC-015538, TC-015539, TC-015547, TC-015548, TC-015554, TC-015555, TC-015561, TC-015562 | [TD-TC-015395.json](<../full_run Nov 30/pulse_pinless_debit/test_data/TD-TC-015395.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-015279, TC-015280, TC-015284–TC-015289, TC-015311, TC-015312, TC-015317–TC-015322, TC-015341, TC-015342, TC-015346–TC-015351, TC-015378, TC-015379, TC-015383–TC-015388, TC-015406, TC-015407, TC-015411–TC-015416, TC-015434, TC-015435, TC-015439–TC-015444, TC-015462, TC-015463, TC-015466–TC-015471, TC-015491, TC-015492, TC-015496–TC-015501 | [TD-TC-015279.step2.timeout-reversal.json](<../full_run Nov 30/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json>): `0330` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-015279, TC-015280, TC-015284–TC-015290, TC-015311, TC-015312, TC-015317–TC-015323, TC-015341, TC-015342, TC-015346–TC-015352, TC-015378, TC-015379, TC-015383–TC-015389, TC-015491, TC-015492, TC-015496–TC-015502, TC-015509, TC-015513, TC-015517, TC-015520, TC-015532, TC-015564–TC-015570 | [TD-TC-015279.step1.purchase.json](<../full_run Nov 30/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json>): `0330` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-015268, TC-015274, TC-015275, TC-015281, TC-015300, TC-015306, TC-015307, TC-015313, TC-015330, TC-015337, TC-015343, TC-015367, TC-015374, TC-015380, TC-015395, TC-015402, TC-015408, TC-015423, TC-015430, TC-015436, TC-015451, TC-015458, TC-015464, TC-015480, TC-015487, TC-015493, TC-015564–TC-015570, TC-015573 | TC-015268: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-015284, TC-015287–TC-015289, TC-015317, TC-015320–TC-015322, TC-015346, TC-015349–TC-015351, TC-015364, TC-015383, TC-015386–TC-015388, TC-015411, TC-015414–TC-015416, TC-015439, TC-015442–TC-015444, TC-015466, TC-015469–TC-015471, TC-015496, TC-015499–TC-015501 | [TD-TC-015284.step2.timeout-reversal.json](<../full_run Nov 30/pulse_pinless_debit/test_data/TD-TC-015284.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.72 Safeway Stored Value (`safeway_stored_value`)

Authorizer code (Appendix C): 18 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-018845, TC-018846, TC-018862, TC-018863, TC-018880, TC-018881, TC-018896, TC-018897, TC-018912, TC-018913, TC-018928, TC-018929, TC-018944, TC-018945, TC-018960, TC-018961, TC-018991, TC-019031, TC-019067, TC-019105, TC-019138, TC-019171, TC-019203, TC-019237, TC-019246, TC-019250, TC-019254, TC-019257, TC-019260, TC-019263, TC-019266, TC-019269, TC-019272, TC-019276, TC-019280, TC-019283, TC-019286, TC-019289, TC-019292, TC-019295, TC-019298, TC-019303, TC-019306, TC-019309, TC-019312, TC-019315, TC-019318, TC-019323, TC-019326, TC-019329, TC-019332, TC-019335, TC-019338, TC-019343, TC-019346, TC-019349, TC-019352, TC-019355, TC-019358, TC-019363, TC-019366, TC-019369, TC-019372, TC-019375, TC-019378, TC-019383, TC-019386, TC-019389, TC-019392, TC-019395 | [TD-TC-018845.step3.totals.json](<../full_run Nov 30/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-019075, TC-019076, TC-019079 | [TD-TC-019075.json](<../full_run Nov 30/safeway_stored_value/test_data/TD-TC-019075.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-018931–TC-018945, TC-019179–TC-019211, TC-019265, TC-019266, TC-019291, TC-019292, TC-019311, TC-019312, TC-019331, TC-019332, TC-019351, TC-019352, TC-019371, TC-019372, TC-019391, TC-019392, TC-019457 | [TD-TC-018931.json](<../full_run Nov 30/safeway_stored_value/test_data/TD-TC-018931.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-018845, TC-018846, TC-018862, TC-018863, TC-018880, TC-018881, TC-018896, TC-018897, TC-018912, TC-018913, TC-018928, TC-018929, TC-018944, TC-018945, TC-018960, TC-018961, TC-018991, TC-019031, TC-019067, TC-019105, TC-019138, TC-019171, TC-019203, TC-019237 | [TD-TC-018845.step3.totals.json](<../full_run Nov 30/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-018900–TC-018903, TC-018905–TC-018912, TC-018916–TC-018919, TC-018921–TC-018928, TC-018932–TC-018935, TC-018937–TC-018944, TC-019124, TC-019125, TC-019130, TC-019132, TC-019133, TC-019136, TC-019137, TC-019157, TC-019158, TC-019163, TC-019165, TC-019166, TC-019169, TC-019170, TC-019190, TC-019191, TC-019195, TC-019197, TC-019198, TC-019201, TC-019202, TC-019420, TC-019422 | [TD-TC-018900.step2.reversal.json](<../full_run Nov 30/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json>): `1031` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-018964, TC-018970, TC-018971, TC-018979, TC-019003, TC-019009, TC-019010, TC-019018, TC-019042, TC-019049, TC-019057, TC-019080, TC-019087, TC-019095, TC-019113, TC-019120, TC-019128, TC-019146, TC-019153, TC-019161, TC-019179, TC-019186, TC-019194, TC-019212, TC-019219, TC-019227, TC-019455–TC-019463, TC-019465–TC-019467 | TC-018964: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-018982–TC-018988, TC-018991, TC-019022–TC-019028, TC-019031, TC-019041, TC-019060–TC-019064, TC-019067, TC-019098–TC-019102, TC-019105, TC-019131–TC-019135, TC-019138, TC-019164–TC-019168, TC-019171, TC-019196–TC-019200, TC-019203, TC-019230–TC-019234, TC-019237 | [TD-TC-018982.step2.completion.json](<../full_run Nov 30/safeway_stored_value/test_data/TD-TC-018982.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.73 Shazam Debit (`shazam_debit`)

Authorizer code (Appendix C): 58 · Card Types sent: 011 (665) · 412 test cases, 714 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 9 | TC-038265, TC-038283, TC-038284, TC-038286, TC-038311, TC-038349, TC-038384, TC-038419, TC-038454 | [TD-TC-038265.step3.timeout-reversal.json](<../full_run Nov 30/shazam_debit/test_data/TD-TC-038265.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-038272, TC-038318, TC-038354, TC-038389, TC-038424, TC-038459 | [TD-TC-038272.step3.totals.json](<../full_run Nov 30/shazam_debit/test_data/TD-TC-038272.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-038243, TC-038250, TC-038251, TC-038261, TC-038288, TC-038295, TC-038296, TC-038306, TC-038327, TC-038335, TC-038345, TC-038362, TC-038370, TC-038380, TC-038397, TC-038405, TC-038415, TC-038432, TC-038440, TC-038450, TC-038588–TC-038593, TC-038595–TC-038603 | TC-038243: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 78 | TC-038144, TC-038147–TC-038149, TC-038162, TC-038165–TC-038167, TC-038180, TC-038183–TC-038185, TC-038197, TC-038200–TC-038202, TC-038214, TC-038217–TC-038219, TC-038231, TC-038234–TC-038236, TC-038240, TC-038241, TC-038262–TC-038269, TC-038271, TC-038272, TC-038308–TC-038315, TC-038317, TC-038318, TC-038346–TC-038351, TC-038353, TC-038354, TC-038381–TC-038386, TC-038388, TC-038389, TC-038416–TC-038421, TC-038423, TC-038424, TC-038451–TC-038456, TC-038458, TC-038459 | [TD-TC-038144.step2.timeout-reversal.json](<../full_run Nov 30/shazam_debit/test_data/TD-TC-038144.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.74 Shazam PINless POS Debit (`shazam_pinless_debit`)

Authorizer code (Appendix C): 58 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-038604–TC-038909 | [TD-TC-038604.json](<../full_run Nov 30/shazam_pinless_debit/test_data/TD-TC-038604.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-038695–TC-038697, TC-038699, TC-038701, TC-038703 | [TD-TC-038695.json](<../full_run Nov 30/shazam_pinless_debit/test_data/TD-TC-038695.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-038788–TC-038815, TC-038864–TC-038866 | [TD-TC-038788.json](<../full_run Nov 30/shazam_pinless_debit/test_data/TD-TC-038788.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-038732–TC-038786, TC-038858–TC-038863, TC-038874, TC-038875, TC-038883, TC-038884, TC-038890, TC-038891, TC-038897, TC-038898 | [TD-TC-038732.json](<../full_run Nov 30/shazam_pinless_debit/test_data/TD-TC-038732.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-038616, TC-038617, TC-038621–TC-038626, TC-038648, TC-038649, TC-038654–TC-038659, TC-038678, TC-038679, TC-038683–TC-038688, TC-038715, TC-038716, TC-038720–TC-038725, TC-038743, TC-038744, TC-038748–TC-038753, TC-038771, TC-038772, TC-038776–TC-038781, TC-038799, TC-038800, TC-038803–TC-038808, TC-038827, TC-038828, TC-038832–TC-038837 | [TD-TC-038616.step2.timeout-reversal.json](<../full_run Nov 30/shazam_pinless_debit/test_data/TD-TC-038616.step2.timeout-reversal.json>): `0728` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-038616, TC-038617, TC-038621–TC-038627, TC-038648, TC-038649, TC-038654–TC-038660, TC-038678, TC-038679, TC-038683–TC-038689, TC-038715, TC-038716, TC-038720–TC-038726, TC-038827, TC-038828, TC-038832–TC-038838, TC-038845, TC-038849, TC-038853, TC-038856, TC-038868, TC-038900–TC-038906 | [TD-TC-038616.step1.purchase.json](<../full_run Nov 30/shazam_pinless_debit/test_data/TD-TC-038616.step1.purchase.json>): `0728` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-038605, TC-038611, TC-038612, TC-038618, TC-038637, TC-038643, TC-038644, TC-038650, TC-038667, TC-038674, TC-038680, TC-038704, TC-038711, TC-038717, TC-038732, TC-038739, TC-038745, TC-038760, TC-038767, TC-038773, TC-038788, TC-038795, TC-038801, TC-038816, TC-038823, TC-038829, TC-038900–TC-038906, TC-038909 | TC-038605: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-038621, TC-038624–TC-038626, TC-038654, TC-038657–TC-038659, TC-038683, TC-038686–TC-038688, TC-038701, TC-038720, TC-038723–TC-038725, TC-038748, TC-038751–TC-038753, TC-038776, TC-038779–TC-038781, TC-038803, TC-038806–TC-038808, TC-038832, TC-038835–TC-038837 | [TD-TC-038621.step2.timeout-reversal.json](<../full_run Nov 30/shazam_pinless_debit/test_data/TD-TC-038621.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.75 Sinclair Proprietary (`sinclair_proprietary`)

Authorizer code (Appendix C): 77 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | 371 | TC-045559–TC-045984, TC-045989–TC-046000 | [TD-TC-045559.step1.purchase.json](<../full_run Nov 30/sinclair_proprietary/test_data/TD-TC-045559.step1.purchase.json>): `050` → `084 (Sinclair)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-045683–TC-045711, TC-045758–TC-045770, TC-045825–TC-045835, TC-045863–TC-045869, TC-045908–TC-045914, TC-045941, TC-045942, TC-045983 | [TD-TC-045683.json](<../full_run Nov 30/sinclair_proprietary/test_data/TD-TC-045683.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-045781, TC-045794, TC-045807, TC-045820, TC-045833, TC-045845, TC-045854, TC-045867 | [TD-TC-045781.step3.totals.json](<../full_run Nov 30/sinclair_proprietary/test_data/TD-TC-045781.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-045985 | [TD-TC-045985.json](<../full_run Nov 30/sinclair_proprietary/test_data/TD-TC-045985.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-045560, TC-045566, TC-045574, TC-045592, TC-045598, TC-045606, TC-045622, TC-045628, TC-045636, TC-045652, TC-045658, TC-045666, TC-045682, TC-045688, TC-045696, TC-045712, TC-045718, TC-045726, TC-045983–TC-045986 | TC-045560: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-045590, TC-045990, TC-045996 | [TD-TC-045590.json](<../full_run Nov 30/sinclair_proprietary/test_data/TD-TC-045590.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-045772, TC-045776–TC-045781, TC-045789–TC-045794, TC-045802–TC-045807, TC-045815–TC-045820, TC-045828–TC-045833, TC-045840–TC-045845, TC-045853, TC-045854, TC-045866, TC-045867 | [TD-TC-045772.step2.completion.json](<../full_run Nov 30/sinclair_proprietary/test_data/TD-TC-045772.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.76 Southern Alliance of States EBT (`southern_alliance_of_states_ebt`)

Authorizer code (Appendix C): 66 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-041736–TC-041738, TC-041740, TC-041741 | [TD-TC-041736.json](<../full_run Nov 30/southern_alliance_of_states_ebt/test_data/TD-TC-041736.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-041841–TC-041873, TC-041958–TC-041964, TC-041994, TC-041995 | [TD-TC-041841.json](<../full_run Nov 30/southern_alliance_of_states_ebt/test_data/TD-TC-041841.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-041630, TC-041636, TC-041637, TC-041645, TC-041667, TC-041673, TC-041674, TC-041682, TC-041703, TC-041710, TC-041718, TC-041742, TC-041749, TC-041757, TC-041775, TC-041782, TC-041790, TC-041808, TC-041815, TC-041823, TC-041841, TC-041848, TC-041856, TC-041874, TC-041881, TC-041889, TC-042037, TC-042039–TC-042046, TC-042048 | TC-041630: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-042038 | TC-042038: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.77 STAR Debit (`star_debit`)

Authorizer code (Appendix C): 07/17/23 · Card Types sent: 011 (716) · 447 test cases, 767 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 9 | TC-015614, TC-015615, TC-015617, TC-015843, TC-015864, TC-015884, TC-015901, TC-015918, TC-015935 | [TD-TC-015614.json](<../full_run Nov 30/star_debit/test_data/TD-TC-015614.json>): `expected approved` → `not supported for this card program (ATL105 10.2.2)` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-015850, TC-015871, TC-015889, TC-015906, TC-015923, TC-015940 | [TD-TC-015850.step3.totals.json](<../full_run Nov 30/star_debit/test_data/TD-TC-015850.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-015576, TC-015583, TC-015584, TC-015595, TC-015619, TC-015626, TC-015627, TC-015638, TC-015656, TC-015664, TC-015675, TC-015691, TC-015699, TC-015710, TC-015726, TC-015734, TC-015745, TC-015761, TC-015769, TC-015780, TC-015798, TC-015806, TC-015817, TC-016067–TC-016073, TC-016075–TC-016081 | TC-015576: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 82 | TC-015598, TC-015601–TC-015603, TC-015642, TC-015645–TC-015647, TC-015678, TC-015681–TC-015683, TC-015713, TC-015716–TC-015718, TC-015748, TC-015751–TC-015753, TC-015783, TC-015786–TC-015788, TC-015820, TC-015823–TC-015825, TC-015833, TC-015834, TC-015840–TC-015847, TC-015849, TC-015850, TC-015861–TC-015868, TC-015870, TC-015871, TC-015881–TC-015886, TC-015888, TC-015889, TC-015898–TC-015903, TC-015905, TC-015906, TC-015915–TC-015920, TC-015922, TC-015923, TC-015932–TC-015937, TC-015939, TC-015940 | [TD-TC-015598.step2.timeout-reversal.json](<../full_run Nov 30/star_debit/test_data/TD-TC-015598.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.78 STAR PINless POS Debit (`star_pinless_debit`)

Authorizer code (Appendix C): 07/17/23 · Card Types sent: 001 (194), 020 (171) · 280 test cases, 384 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 280 | TC-016082–TC-016388 | [TD-TC-016082.json](<../full_run Nov 30/star_pinless_debit/test_data/TD-TC-016082.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-016173–TC-016175, TC-016177, TC-016179, TC-016181 | [TD-TC-016173.json](<../full_run Nov 30/star_pinless_debit/test_data/TD-TC-016173.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 28 | TC-016266–TC-016294, TC-016343–TC-016345 | [TD-TC-016266.json](<../full_run Nov 30/star_pinless_debit/test_data/TD-TC-016266.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-016210–TC-016264, TC-016337–TC-016342, TC-016353, TC-016354, TC-016362, TC-016363, TC-016369, TC-016370, TC-016376, TC-016377 | [TD-TC-016210.json](<../full_run Nov 30/star_pinless_debit/test_data/TD-TC-016210.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-016094, TC-016095, TC-016099–TC-016104, TC-016126, TC-016127, TC-016132–TC-016137, TC-016156, TC-016157, TC-016161–TC-016166, TC-016193, TC-016194, TC-016198–TC-016203, TC-016221, TC-016222, TC-016226–TC-016231, TC-016249, TC-016250, TC-016254–TC-016259, TC-016277, TC-016278, TC-016281–TC-016286, TC-016306, TC-016307, TC-016311–TC-016316 | [TD-TC-016094.step2.timeout-reversal.json](<../full_run Nov 30/star_pinless_debit/test_data/TD-TC-016094.step2.timeout-reversal.json>): `0930` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-016094, TC-016095, TC-016099–TC-016105, TC-016126, TC-016127, TC-016132–TC-016138, TC-016156, TC-016157, TC-016161–TC-016167, TC-016193, TC-016194, TC-016198–TC-016204, TC-016306, TC-016307, TC-016311–TC-016317, TC-016324, TC-016328, TC-016332, TC-016335, TC-016347, TC-016379–TC-016385 | [TD-TC-016094.step1.purchase.json](<../full_run Nov 30/star_pinless_debit/test_data/TD-TC-016094.step1.purchase.json>): `0930` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-016083, TC-016089, TC-016090, TC-016096, TC-016115, TC-016121, TC-016122, TC-016128, TC-016145, TC-016152, TC-016158, TC-016182, TC-016189, TC-016195, TC-016210, TC-016217, TC-016223, TC-016238, TC-016245, TC-016251, TC-016266, TC-016273, TC-016279, TC-016295, TC-016302, TC-016308, TC-016379–TC-016385, TC-016388 | TC-016083: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-016099, TC-016102–TC-016104, TC-016132, TC-016135–TC-016137, TC-016161, TC-016164–TC-016166, TC-016179, TC-016198, TC-016201–TC-016203, TC-016226, TC-016229–TC-016231, TC-016254, TC-016257–TC-016259, TC-016281, TC-016284–TC-016286, TC-016311, TC-016314–TC-016316 | [TD-TC-016099.step2.timeout-reversal.json](<../full_run Nov 30/star_pinless_debit/test_data/TD-TC-016099.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.79 STAR Signature Debit Signature Debit (`star_signature_debit_signature_debit`)

Authorizer code (Appendix C): 84/85 · Card Types sent: 020 (518), 001 (205) · 447 test cases, 764 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-04 | STAR Signature Debit requests send Card Type 001 (BUYPASS fleet) | High | 205 | TC-047880–TC-047891, TC-047896–TC-047898, TC-047908–TC-047927, TC-047932–TC-047935, TC-047945–TC-047950, TC-047952–TC-047962, TC-047967, TC-047969, TC-047979–TC-048001, TC-048006, TC-048008, TC-048018–TC-048033, TC-048038, TC-048040, TC-048050–TC-048065, TC-048070, TC-048072, TC-048082–TC-048097, TC-048102, TC-048103, TC-048113–TC-048129, TC-048134, TC-048136, TC-048146–TC-048151, TC-048168, TC-048170, TC-048171, TC-048188, TC-048190, TC-048193, TC-048209, TC-048210, TC-048226, TC-048227, TC-048243, TC-048244, TC-048260, TC-048261, TC-048277, TC-048278, TC-048294–TC-048309, TC-048311, TC-048312, TC-048314, TC-048315, TC-048317, TC-048319, TC-048321, TC-048323, TC-048325–TC-048345, TC-048351 | [TD-TC-047880.json](<../full_run Nov 30/star_signature_debit_signature_debit/test_data/TD-TC-047880.json>): `001` → `020 (original) / 011 (follow-up when Settlement Type = S)` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-047984, TC-047985, TC-047990 | [TD-TC-047984.json](<../full_run Nov 30/star_signature_debit_signature_debit/test_data/TD-TC-047984.json>): `expected approved` → `not supported for this card program (ATL105 10.4.2)` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-048166, TC-048186, TC-048206, TC-048223, TC-048240, TC-048257, TC-048274, TC-048291 | [TD-TC-048166.step3.totals.json](<../full_run Nov 30/star_signature_debit_signature_debit/test_data/TD-TC-048166.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 161 | TC-047892–TC-047895, TC-047899–TC-047906, TC-047928–TC-047931, TC-047936–TC-047943, TC-047951, TC-047963–TC-047966, TC-047970–TC-047977, TC-048002–TC-048005, TC-048009–TC-048016, TC-048034–TC-048037, TC-048041–TC-048048, TC-048066–TC-048069, TC-048073–TC-048080, TC-048098–TC-048101, TC-048104–TC-048111, TC-048130–TC-048133, TC-048137–TC-048144, TC-048152, TC-048153, TC-048156, TC-048158, TC-048159, TC-048164, TC-048165, TC-048172, TC-048173, TC-048176, TC-048178, TC-048179, TC-048184, TC-048185, TC-048191, TC-048194, TC-048195, TC-048198, TC-048200, TC-048201, TC-048204, TC-048205, TC-048211, TC-048212, TC-048215, TC-048217, TC-048218, TC-048221, TC-048222, TC-048228, TC-048229, TC-048232, TC-048234, TC-048235, TC-048238, TC-048239, TC-048245, TC-048246, TC-048249, TC-048251, TC-048252, TC-048255, TC-048256, TC-048262, TC-048263, TC-048266, TC-048268, TC-048269, TC-048272, TC-048273, TC-048279, TC-048280, TC-048283, TC-048285, TC-048286, TC-048289, TC-048290, TC-048310, TC-048313, TC-048316, TC-048318, TC-048320, TC-048322, TC-048324 | [TD-TC-047892.step2.reversal.json](<../full_run Nov 30/star_signature_debit_signature_debit/test_data/TD-TC-047892.step2.reversal.json>): `0728` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 148 | TC-047892–TC-047895, TC-047899–TC-047907, TC-047928–TC-047931, TC-047936–TC-047944, TC-047951, TC-047963–TC-047966, TC-047970–TC-047978, TC-048002–TC-048005, TC-048009–TC-048017, TC-048130–TC-048133, TC-048137–TC-048145, TC-048152–TC-048167, TC-048172–TC-048187, TC-048191, TC-048192, TC-048194–TC-048207, TC-048211–TC-048224, TC-048279–TC-048292, TC-048310, TC-048313, TC-048316, TC-048318, TC-048324, TC-048348 | [TD-TC-047892.step1.purchase.json](<../full_run Nov 30/star_signature_debit_signature_debit/test_data/TD-TC-047892.step1.purchase.json>): `0728` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 31 | TC-047881, TC-047887, TC-047888, TC-047896, TC-047917, TC-047923, TC-047924, TC-047932, TC-047952, TC-047959, TC-047967, TC-047991, TC-047998, TC-048006, TC-048023, TC-048030, TC-048038, TC-048055, TC-048062, TC-048070, TC-048087, TC-048094, TC-048102, TC-048119, TC-048126, TC-048134, TC-048346–TC-048351 | TC-047881: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-048157–TC-048163, TC-048166, TC-048177–TC-048183, TC-048186, TC-048192, TC-048199–TC-048203, TC-048206, TC-048216–TC-048220, TC-048223, TC-048233–TC-048237, TC-048240, TC-048250–TC-048254, TC-048257, TC-048267–TC-048271, TC-048274, TC-048284–TC-048288, TC-048291 | [TD-TC-048157.step2.completion.json](<../full_run Nov 30/star_signature_debit_signature_debit/test_data/TD-TC-048157.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.80 Stored Value Systems Stored Value (`stored_value_systems_stored_value`)

Authorizer code (Appendix C): 71 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-043101, TC-043102, TC-043118, TC-043119, TC-043136, TC-043137, TC-043152, TC-043153, TC-043168, TC-043169, TC-043184, TC-043185, TC-043200, TC-043201, TC-043216, TC-043217, TC-043247, TC-043287, TC-043323, TC-043361, TC-043394, TC-043427, TC-043459, TC-043493, TC-043502, TC-043506, TC-043510, TC-043513, TC-043516, TC-043519, TC-043522, TC-043525, TC-043528, TC-043532, TC-043536, TC-043539, TC-043542, TC-043545, TC-043548, TC-043551, TC-043554, TC-043559, TC-043562, TC-043565, TC-043568, TC-043571, TC-043574, TC-043579, TC-043582, TC-043585, TC-043588, TC-043591, TC-043594, TC-043599, TC-043602, TC-043605, TC-043608, TC-043611, TC-043614, TC-043619, TC-043622, TC-043625, TC-043628, TC-043631, TC-043634, TC-043639, TC-043642, TC-043645, TC-043648, TC-043651 | [TD-TC-043101.step3.totals.json](<../full_run Nov 30/stored_value_systems_stored_value/test_data/TD-TC-043101.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-043331, TC-043332, TC-043335 | [TD-TC-043331.json](<../full_run Nov 30/stored_value_systems_stored_value/test_data/TD-TC-043331.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-043187–TC-043201, TC-043435–TC-043467, TC-043521, TC-043522, TC-043547, TC-043548, TC-043567, TC-043568, TC-043587, TC-043588, TC-043607, TC-043608, TC-043627, TC-043628, TC-043647, TC-043648, TC-043713 | [TD-TC-043187.json](<../full_run Nov 30/stored_value_systems_stored_value/test_data/TD-TC-043187.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-043101, TC-043102, TC-043118, TC-043119, TC-043136, TC-043137, TC-043152, TC-043153, TC-043168, TC-043169, TC-043184, TC-043185, TC-043200, TC-043201, TC-043216, TC-043217, TC-043247, TC-043287, TC-043323, TC-043361, TC-043394, TC-043427, TC-043459, TC-043493 | [TD-TC-043101.step3.totals.json](<../full_run Nov 30/stored_value_systems_stored_value/test_data/TD-TC-043101.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-043156–TC-043159, TC-043161–TC-043168, TC-043172–TC-043175, TC-043177–TC-043184, TC-043188–TC-043191, TC-043193–TC-043200, TC-043380, TC-043381, TC-043386, TC-043388, TC-043389, TC-043392, TC-043393, TC-043413, TC-043414, TC-043419, TC-043421, TC-043422, TC-043425, TC-043426, TC-043446, TC-043447, TC-043451, TC-043453, TC-043454, TC-043457, TC-043458, TC-043676, TC-043678 | [TD-TC-043156.step2.reversal.json](<../full_run Nov 30/stored_value_systems_stored_value/test_data/TD-TC-043156.step2.reversal.json>): `0532` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-043220, TC-043226, TC-043227, TC-043235, TC-043259, TC-043265, TC-043266, TC-043274, TC-043298, TC-043305, TC-043313, TC-043336, TC-043343, TC-043351, TC-043369, TC-043376, TC-043384, TC-043402, TC-043409, TC-043417, TC-043435, TC-043442, TC-043450, TC-043468, TC-043475, TC-043483, TC-043711–TC-043719, TC-043721–TC-043723 | TC-043220: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-043238–TC-043244, TC-043247, TC-043278–TC-043284, TC-043287, TC-043297, TC-043316–TC-043320, TC-043323, TC-043354–TC-043358, TC-043361, TC-043387–TC-043391, TC-043394, TC-043420–TC-043424, TC-043427, TC-043452–TC-043456, TC-043459, TC-043486–TC-043490, TC-043493 | [TD-TC-043238.step2.completion.json](<../full_run Nov 30/stored_value_systems_stored_value/test_data/TD-TC-043238.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.81 Sun Oil Proprietary (`sun_oil_proprietary`)

Authorizer code (Appendix C): 34 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-025571–TC-025599, TC-025646–TC-025658, TC-025713–TC-025723, TC-025751–TC-025757, TC-025796–TC-025802, TC-025829, TC-025830, TC-025871 | [TD-TC-025571.json](<../full_run Nov 30/sun_oil_proprietary/test_data/TD-TC-025571.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-025669, TC-025682, TC-025695, TC-025708, TC-025721, TC-025733, TC-025742, TC-025755 | [TD-TC-025669.step3.totals.json](<../full_run Nov 30/sun_oil_proprietary/test_data/TD-TC-025669.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-025873 | [TD-TC-025873.json](<../full_run Nov 30/sun_oil_proprietary/test_data/TD-TC-025873.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-025448, TC-025454, TC-025462, TC-025480, TC-025486, TC-025494, TC-025510, TC-025516, TC-025524, TC-025540, TC-025546, TC-025554, TC-025570, TC-025576, TC-025584, TC-025600, TC-025606, TC-025614, TC-025871–TC-025874 | TC-025448: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-025478, TC-025878, TC-025884 | [TD-TC-025478.json](<../full_run Nov 30/sun_oil_proprietary/test_data/TD-TC-025478.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-025660, TC-025664–TC-025669, TC-025677–TC-025682, TC-025690–TC-025695, TC-025703–TC-025708, TC-025716–TC-025721, TC-025728–TC-025733, TC-025741, TC-025742, TC-025754, TC-025755 | [TD-TC-025660.step2.completion.json](<../full_run Nov 30/sun_oil_proprietary/test_data/TD-TC-025660.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; Appendix E has 085 Sunoco - confirm Sun Oil = Sunoco.

### A.82 Texaco Proprietary (`texaco_proprietary`)

Authorizer code (Appendix C): 20 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-020405–TC-020433, TC-020480–TC-020492, TC-020547–TC-020557, TC-020585–TC-020591, TC-020630–TC-020636, TC-020663, TC-020664, TC-020705 | [TD-TC-020405.json](<../full_run Nov 30/texaco_proprietary/test_data/TD-TC-020405.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-020503, TC-020516, TC-020529, TC-020542, TC-020555, TC-020567, TC-020576, TC-020589 | [TD-TC-020503.step3.totals.json](<../full_run Nov 30/texaco_proprietary/test_data/TD-TC-020503.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-020707 | [TD-TC-020707.json](<../full_run Nov 30/texaco_proprietary/test_data/TD-TC-020707.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-020282, TC-020288, TC-020296, TC-020314, TC-020320, TC-020328, TC-020344, TC-020350, TC-020358, TC-020374, TC-020380, TC-020388, TC-020404, TC-020410, TC-020418, TC-020434, TC-020440, TC-020448, TC-020705–TC-020708 | TC-020282: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-020312, TC-020712, TC-020718 | [TD-TC-020312.json](<../full_run Nov 30/texaco_proprietary/test_data/TD-TC-020312.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-020494, TC-020498–TC-020503, TC-020511–TC-020516, TC-020524–TC-020529, TC-020537–TC-020542, TC-020550–TC-020555, TC-020562–TC-020567, TC-020575, TC-020576, TC-020588, TC-020589 | [TD-TC-020494.step2.completion.json](<../full_run Nov 30/texaco_proprietary/test_data/TD-TC-020494.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 050 (Valero Energy Corporation) sent; no Texaco code in Appendix E - 056 Generic proprietary?.

### A.83 The Home Depot Gift Card Stored Value (`the_home_depot_gift_card_stored_value`)

Authorizer code (Appendix C): 54 · Card Types sent: 078 (818) · 542 test cases, 905 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-05 | Totals Request uses the Card Label of another program | Medium | 70 | TC-036019, TC-036020, TC-036036, TC-036037, TC-036054, TC-036055, TC-036070, TC-036071, TC-036086, TC-036087, TC-036102, TC-036103, TC-036118, TC-036119, TC-036134, TC-036135, TC-036165, TC-036205, TC-036241, TC-036279, TC-036312, TC-036345, TC-036377, TC-036411, TC-036420, TC-036424, TC-036428, TC-036431, TC-036434, TC-036437, TC-036440, TC-036443, TC-036446, TC-036450, TC-036454, TC-036457, TC-036460, TC-036463, TC-036466, TC-036469, TC-036472, TC-036477, TC-036480, TC-036483, TC-036486, TC-036489, TC-036492, TC-036497, TC-036500, TC-036503, TC-036506, TC-036509, TC-036512, TC-036517, TC-036520, TC-036523, TC-036526, TC-036529, TC-036532, TC-036537, TC-036540, TC-036543, TC-036546, TC-036549, TC-036552, TC-036557, TC-036560, TC-036563, TC-036566, TC-036569 | [TD-TC-036019.step3.totals.json](<../full_run Nov 30/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json>): `CC` → `SV2` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 3 | TC-036249, TC-036250, TC-036253 | [TD-TC-036249.json](<../full_run Nov 30/the_home_depot_gift_card_stored_value/test_data/TD-TC-036249.json>): `expected approved` → `not supported for this card program (ATL105 10.7.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 58 | TC-036105–TC-036119, TC-036353–TC-036385, TC-036439, TC-036440, TC-036465, TC-036466, TC-036485, TC-036486, TC-036505, TC-036506, TC-036525, TC-036526, TC-036545, TC-036546, TC-036565, TC-036566, TC-036631 | [TD-TC-036105.json](<../full_run Nov 30/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 24 | TC-036019, TC-036020, TC-036036, TC-036037, TC-036054, TC-036055, TC-036070, TC-036071, TC-036086, TC-036087, TC-036102, TC-036103, TC-036118, TC-036119, TC-036134, TC-036135, TC-036165, TC-036205, TC-036241, TC-036279, TC-036312, TC-036345, TC-036377, TC-036411 | [TD-TC-036019.step3.totals.json](<../full_run Nov 30/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Leave out the CC bucket and send Grand Total 00000000` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 59 | TC-036074–TC-036077, TC-036079–TC-036086, TC-036090–TC-036093, TC-036095–TC-036102, TC-036106–TC-036109, TC-036111–TC-036118, TC-036298, TC-036299, TC-036304, TC-036306, TC-036307, TC-036310, TC-036311, TC-036331, TC-036332, TC-036337, TC-036339, TC-036340, TC-036343, TC-036344, TC-036364, TC-036365, TC-036369, TC-036371, TC-036372, TC-036375, TC-036376, TC-036594, TC-036596 | [TD-TC-036074.step2.reversal.json](<../full_run Nov 30/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json>): `1132` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 37 | TC-036138, TC-036144, TC-036145, TC-036153, TC-036177, TC-036183, TC-036184, TC-036192, TC-036216, TC-036223, TC-036231, TC-036254, TC-036261, TC-036269, TC-036287, TC-036294, TC-036302, TC-036320, TC-036327, TC-036335, TC-036353, TC-036360, TC-036368, TC-036386, TC-036393, TC-036401, TC-036629–TC-036637, TC-036639–TC-036641 | TC-036138: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-036156–TC-036162, TC-036165, TC-036196–TC-036202, TC-036205, TC-036215, TC-036234–TC-036238, TC-036241, TC-036272–TC-036276, TC-036279, TC-036305–TC-036309, TC-036312, TC-036338–TC-036342, TC-036345, TC-036370–TC-036374, TC-036377, TC-036404–TC-036408, TC-036411 | [TD-TC-036156.step2.completion.json](<../full_run Nov 30/the_home_depot_gift_card_stored_value/test_data/TD-TC-036156.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 078 (Phone) sent for every stored value request; Appendix E has 079 Stored value - confirm which code the program uses.

### A.84 Transactive EBT (Illinois) EBT (`transactive_ebt_illinois_ebt`)

Authorizer code (Appendix C): 62 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-039437–TC-039439, TC-039441, TC-039442 | [TD-TC-039437.json](<../full_run Nov 30/transactive_ebt_illinois_ebt/test_data/TD-TC-039437.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-039542–TC-039574, TC-039659–TC-039665, TC-039695, TC-039696 | [TD-TC-039542.json](<../full_run Nov 30/transactive_ebt_illinois_ebt/test_data/TD-TC-039542.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-039331, TC-039337, TC-039338, TC-039346, TC-039368, TC-039374, TC-039375, TC-039383, TC-039404, TC-039411, TC-039419, TC-039443, TC-039450, TC-039458, TC-039476, TC-039483, TC-039491, TC-039509, TC-039516, TC-039524, TC-039542, TC-039549, TC-039557, TC-039575, TC-039582, TC-039590, TC-039738, TC-039740–TC-039747, TC-039749 | TC-039331: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-039739 | TC-039739: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.85 Transactive EBT (Texas) EBT (`transactive_ebt_texas_ebt`)

Authorizer code (Appendix C): 53 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-035693–TC-035695, TC-035697, TC-035698 | [TD-TC-035693.json](<../full_run Nov 30/transactive_ebt_texas_ebt/test_data/TD-TC-035693.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-035798–TC-035830, TC-035915–TC-035921, TC-035951, TC-035952 | [TD-TC-035798.json](<../full_run Nov 30/transactive_ebt_texas_ebt/test_data/TD-TC-035798.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-035587, TC-035593, TC-035594, TC-035602, TC-035624, TC-035630, TC-035631, TC-035639, TC-035660, TC-035667, TC-035675, TC-035699, TC-035706, TC-035714, TC-035732, TC-035739, TC-035747, TC-035765, TC-035772, TC-035780, TC-035798, TC-035805, TC-035813, TC-035831, TC-035838, TC-035846, TC-035994, TC-035996–TC-036003, TC-036005 | TC-035587: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-035995 | TC-035995: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.86 Unocal Corporation Proprietary (`unocal_corporation_proprietary`)

Authorizer code (Appendix C): 95 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | 371 | TC-050581–TC-051006, TC-051011–TC-051022 | [TD-TC-050581.step1.purchase.json](<../full_run Nov 30/unocal_corporation_proprietary/test_data/TD-TC-050581.step1.purchase.json>): `050` → `077 (Unocal)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-050705–TC-050733, TC-050780–TC-050792, TC-050847–TC-050857, TC-050885–TC-050891, TC-050930–TC-050936, TC-050963, TC-050964, TC-051005 | [TD-TC-050705.json](<../full_run Nov 30/unocal_corporation_proprietary/test_data/TD-TC-050705.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-050803, TC-050816, TC-050829, TC-050842, TC-050855, TC-050867, TC-050876, TC-050889 | [TD-TC-050803.step3.totals.json](<../full_run Nov 30/unocal_corporation_proprietary/test_data/TD-TC-050803.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-051007 | [TD-TC-051007.json](<../full_run Nov 30/unocal_corporation_proprietary/test_data/TD-TC-051007.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-050582, TC-050588, TC-050596, TC-050614, TC-050620, TC-050628, TC-050644, TC-050650, TC-050658, TC-050674, TC-050680, TC-050688, TC-050704, TC-050710, TC-050718, TC-050734, TC-050740, TC-050748, TC-051005–TC-051008 | TC-050582: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-050612, TC-051012, TC-051018 | [TD-TC-050612.json](<../full_run Nov 30/unocal_corporation_proprietary/test_data/TD-TC-050612.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-050794, TC-050798–TC-050803, TC-050811–TC-050816, TC-050824–TC-050829, TC-050837–TC-050842, TC-050850–TC-050855, TC-050862–TC-050867, TC-050875, TC-050876, TC-050888, TC-050889 | [TD-TC-050794.step2.completion.json](<../full_run Nov 30/unocal_corporation_proprietary/test_data/TD-TC-050794.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.87 Valero Fleet (`valero_fleet`)

Authorizer code (Appendix C): - · Card Types sent: 070 (581) · 378 test cases, 619 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 49 | TC-014082–TC-014113, TC-014200–TC-014211, TC-014262–TC-014269, TC-014337 | [TD-TC-014082.json](<../full_run Nov 30/valero_fleet/test_data/TD-TC-014082.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-014156, TC-014169, TC-014182, TC-014195, TC-014208, TC-014220 | [TD-TC-014156.step3.totals.json](<../full_run Nov 30/valero_fleet/test_data/TD-TC-014156.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-014327, TC-014333 | [TD-TC-014327.json](<../full_run Nov 30/valero_fleet/test_data/TD-TC-014327.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 40 | TC-013943, TC-013950, TC-013959, TC-013982, TC-013989, TC-013990, TC-013998, TC-014015, TC-014022, TC-014023, TC-014031, TC-014048, TC-014055, TC-014056, TC-014064, TC-014081, TC-014088, TC-014089, TC-014097, TC-014114, TC-014121, TC-014122, TC-014130, TC-014321–TC-014337 | TC-013943: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-013979, TC-014341, TC-014350 | [TD-TC-013979.json](<../full_run Nov 30/valero_fleet/test_data/TD-TC-013979.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-014147, TC-014151–TC-014156, TC-014164–TC-014169, TC-014177–TC-014182, TC-014190–TC-014195, TC-014203–TC-014208, TC-014215–TC-014220 | [TD-TC-014147.step2.completion.json](<../full_run Nov 30/valero_fleet/test_data/TD-TC-014147.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.88 Valero Proprietary (`valero_proprietary`)

Authorizer code (Appendix C): 05 · Card Types sent: 050 (611) · 373 test cases, 663 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 67 | TC-014480–TC-014508, TC-014555–TC-014567, TC-014622–TC-014632, TC-014660–TC-014666, TC-014705–TC-014711, TC-014738, TC-014739, TC-014780 | [TD-TC-014480.json](<../full_run Nov 30/valero_proprietary/test_data/TD-TC-014480.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-014578, TC-014591, TC-014604, TC-014617, TC-014630, TC-014642, TC-014651, TC-014664 | [TD-TC-014578.step3.totals.json](<../full_run Nov 30/valero_proprietary/test_data/TD-TC-014578.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-014782 | [TD-TC-014782.json](<../full_run Nov 30/valero_proprietary/test_data/TD-TC-014782.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 22 | TC-014357, TC-014363, TC-014371, TC-014389, TC-014395, TC-014403, TC-014419, TC-014425, TC-014433, TC-014449, TC-014455, TC-014463, TC-014479, TC-014485, TC-014493, TC-014509, TC-014515, TC-014523, TC-014780–TC-014783 | TC-014357: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-014387, TC-014787, TC-014793 | [TD-TC-014387.json](<../full_run Nov 30/valero_proprietary/test_data/TD-TC-014387.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 41 | TC-014569, TC-014573–TC-014578, TC-014586–TC-014591, TC-014599–TC-014604, TC-014612–TC-014617, TC-014625–TC-014630, TC-014637–TC-014642, TC-014650, TC-014651, TC-014663, TC-014664 | [TD-TC-014569.step2.completion.json](<../full_run Nov 30/valero_proprietary/test_data/TD-TC-014569.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.89 Visa Credit (`visa_credit`)

Authorizer code (Appendix C): 02 · Card Types sent: 020 (1360) · 844 test cases, 1,437 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 10 | TC-012860, TC-012883, TC-012906, TC-012926, TC-012946, TC-012966, TC-012986, TC-013006, TC-013020, TC-013046 | [TD-TC-012860.step3.totals.json](<../full_run Nov 30/visa_credit/test_data/TD-TC-012860.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 2 | TC-013343, TC-013344 | [TD-TC-013343.json](<../full_run Nov 30/visa_credit/test_data/TD-TC-013343.json>): `0228` → `A value that meets: AN, variable length 51.` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-013343 | [TD-TC-013343.json](<../full_run Nov 30/visa_credit/test_data/TD-TC-013343.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-13 | Approved Purchase / Authorization Only step accepts several Response Codes | Low | 13 | TC-012598–TC-012604, TC-013024–TC-013029 | TC-012598: `any of 0, 1, 2` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 94 | TC-012466, TC-012472, TC-012473, TC-012477, TC-012489, TC-012490, TC-012494, TC-012511, TC-012517, TC-012518, TC-012522, TC-012535, TC-012536, TC-012540, TC-012555, TC-012562, TC-012566, TC-012579, TC-012580, TC-012584, TC-012597, TC-012606, TC-012613, TC-012617, TC-012629, TC-012630, TC-012634, TC-012645, TC-012652, TC-012656, TC-012669, TC-012670, TC-012674, TC-012687, TC-012694, TC-012698, TC-012710, TC-012711, TC-012715, TC-012727, TC-012734, TC-012738, TC-012751, TC-012752, TC-012756, TC-012773, TC-012780, TC-012784, TC-012796, TC-012797, TC-012801, TC-012853, TC-012854, TC-012876, TC-012877, TC-012901, TC-012902, TC-012921, TC-012922, TC-012941, TC-012942, TC-012961, TC-012962, TC-012981, TC-012982, TC-013001, TC-013002, TC-013024–TC-013029, TC-013249, TC-013250, TC-013261, TC-013262, TC-013275, TC-013276, TC-013285, TC-013286, TC-013295, TC-013296, TC-013300, TC-013306, TC-013337, TC-013338, TC-013340–TC-013348 | TC-012466: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 82 | TC-012848–TC-012852, TC-012855, TC-012856, TC-012860, TC-012871–TC-012875, TC-012878, TC-012879, TC-012883, TC-012889, TC-012896–TC-012900, TC-012906, TC-012916–TC-012920, TC-012926, TC-012936–TC-012940, TC-012946, TC-012956–TC-012960, TC-012966, TC-012976–TC-012980, TC-012986, TC-012996–TC-013000, TC-013006, TC-013016, TC-013020, TC-013042, TC-013046, TC-013245–TC-013248, TC-013251, TC-013252, TC-013257–TC-013260, TC-013263, TC-013264, TC-013268, TC-013271–TC-013274, TC-013281–TC-013284, TC-013291–TC-013294 | [TD-TC-012848.step2.completion.json](<../full_run Nov 30/visa_credit/test_data/TD-TC-012848.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |
| DF-19 | Subsequent Credential on File transaction without Table 049 sub-table 02 (Transaction Initiation Indicator) | Medium | 1 | TC-012766 | [TD-TC-012766.json](<../full_run Nov 30/visa_credit/test_data/TD-TC-012766.json>): `Table 049 = 111Y - no sub-table 02` → `049/02 = C (cardholder-initiated) or M (merchant-initiated)` |

### A.90 Voyager Fleet (`voyager_fleet`)

Authorizer code (Appendix C): 94 · Card Types sent: 001 (698) · 472 test cases, 740 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | 470 | TC-050070–TC-050561, TC-050565–TC-050580 | [TD-TC-050070.step1.purchase.json](<../full_run Nov 30/voyager_fleet/test_data/TD-TC-050070.step1.purchase.json>): `001` → `060 (Voyager)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 44 | TC-050157–TC-050170, TC-050388–TC-050418, TC-050470–TC-050472, TC-050542 | [TD-TC-050157.step1.purchase.json](<../full_run Nov 30/voyager_fleet/test_data/TD-TC-050157.step1.purchase.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-050212, TC-050256, TC-050287, TC-050318, TC-050349, TC-050380, TC-050410, TC-050442 | [TD-TC-050212.step3.totals.json](<../full_run Nov 30/voyager_fleet/test_data/TD-TC-050212.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 472 | TC-050070–TC-050580 | TC-050070: `94 Voyager Fleet` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 1 | TC-050226 | [TD-TC-050226.json](<../full_run Nov 30/voyager_fleet/test_data/TD-TC-050226.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-050185, TC-050205–TC-050212, TC-050249–TC-050256, TC-050282–TC-050287, TC-050313–TC-050318, TC-050344–TC-050349, TC-050375–TC-050380, TC-050405–TC-050410, TC-050437–TC-050442 | [TD-TC-050185.step2.completion.json](<../full_run Nov 30/voyager_fleet/test_data/TD-TC-050185.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.91 Walmart MDEX EBT (`walmart_mdex_ebt`)

Authorizer code (Appendix C): 50 (WIC) · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-034853–TC-034855, TC-034857, TC-034858 | [TD-TC-034853.json](<../full_run Nov 30/walmart_mdex_ebt/test_data/TD-TC-034853.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-034958–TC-034990, TC-035075–TC-035081, TC-035111, TC-035112 | [TD-TC-034958.json](<../full_run Nov 30/walmart_mdex_ebt/test_data/TD-TC-034958.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-034747, TC-034753, TC-034754, TC-034762, TC-034784, TC-034790, TC-034791, TC-034799, TC-034820, TC-034827, TC-034835, TC-034859, TC-034866, TC-034874, TC-034892, TC-034899, TC-034907, TC-034925, TC-034932, TC-034940, TC-034958, TC-034965, TC-034973, TC-034991, TC-034998, TC-035006, TC-035154, TC-035156–TC-035163, TC-035165 | TC-034747: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-035155 | TC-035155: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

Card Type to confirm: 073 (EBT food stamps) sent; Appendix C types Walmart MDEX as WIC, but 10.5.5.4 does not list it as an eWIC authorizer - confirm.

### A.92 Wells Fargo Direct Debit (`wells_fargo_direct_debit`)

Authorizer code (Appendix C): 45 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-031962, TC-031974, TC-031975, TC-031977, TC-032001, TC-032036, TC-032071 | [TD-TC-031962.step3.timeout-reversal.json](<../full_run Nov 30/wells_fargo_direct_debit/test_data/TD-TC-031962.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-031967, TC-032006, TC-032041, TC-032076 | [TD-TC-031967.step3.totals.json](<../full_run Nov 30/wells_fargo_direct_debit/test_data/TD-TC-031967.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-032171 | [TD-TC-032171.json](<../full_run Nov 30/wells_fargo_direct_debit/test_data/TD-TC-032171.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-031939, TC-031947, TC-031957, TC-031978, TC-031986, TC-031996, TC-032013, TC-032021, TC-032031, TC-032048, TC-032056, TC-032066, TC-032170–TC-032176 | TC-031939: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-031873, TC-031876–TC-031878, TC-031891, TC-031894–TC-031896, TC-031909, TC-031912–TC-031914, TC-031927, TC-031930–TC-031932, TC-031937, TC-031938, TC-031959–TC-031964, TC-031966, TC-031967, TC-031998–TC-032003, TC-032005, TC-032006, TC-032033–TC-032038, TC-032040, TC-032041, TC-032068–TC-032073, TC-032075, TC-032076 | [TD-TC-031873.step2.timeout-reversal.json](<../full_run Nov 30/wells_fargo_direct_debit/test_data/TD-TC-031873.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.93 Wells Fargo Direct PINless POS Debit (`wells_fargo_direct_pinless_debit`)

Authorizer code (Appendix C): 45 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-032177–TC-032482 | [TD-TC-032177.json](<../full_run Nov 30/wells_fargo_direct_pinless_debit/test_data/TD-TC-032177.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-032268–TC-032270, TC-032272, TC-032274, TC-032276 | [TD-TC-032268.json](<../full_run Nov 30/wells_fargo_direct_pinless_debit/test_data/TD-TC-032268.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-032361–TC-032388, TC-032437–TC-032439 | [TD-TC-032361.json](<../full_run Nov 30/wells_fargo_direct_pinless_debit/test_data/TD-TC-032361.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-032305–TC-032359, TC-032431–TC-032436, TC-032447, TC-032448, TC-032456, TC-032457, TC-032463, TC-032464, TC-032470, TC-032471 | [TD-TC-032305.json](<../full_run Nov 30/wells_fargo_direct_pinless_debit/test_data/TD-TC-032305.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-032189, TC-032190, TC-032194–TC-032199, TC-032221, TC-032222, TC-032227–TC-032232, TC-032251, TC-032252, TC-032256–TC-032261, TC-032288, TC-032289, TC-032293–TC-032298, TC-032316, TC-032317, TC-032321–TC-032326, TC-032344, TC-032345, TC-032349–TC-032354, TC-032372, TC-032373, TC-032376–TC-032381, TC-032400, TC-032401, TC-032405–TC-032410 | [TD-TC-032189.step2.timeout-reversal.json](<../full_run Nov 30/wells_fargo_direct_pinless_debit/test_data/TD-TC-032189.step2.timeout-reversal.json>): `0230` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-032189, TC-032190, TC-032194–TC-032200, TC-032221, TC-032222, TC-032227–TC-032233, TC-032251, TC-032252, TC-032256–TC-032262, TC-032288, TC-032289, TC-032293–TC-032299, TC-032400, TC-032401, TC-032405–TC-032411, TC-032418, TC-032422, TC-032426, TC-032429, TC-032441, TC-032473–TC-032479 | [TD-TC-032189.step1.purchase.json](<../full_run Nov 30/wells_fargo_direct_pinless_debit/test_data/TD-TC-032189.step1.purchase.json>): `0230` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-032178, TC-032184, TC-032185, TC-032191, TC-032210, TC-032216, TC-032217, TC-032223, TC-032240, TC-032247, TC-032253, TC-032277, TC-032284, TC-032290, TC-032305, TC-032312, TC-032318, TC-032333, TC-032340, TC-032346, TC-032361, TC-032368, TC-032374, TC-032389, TC-032396, TC-032402, TC-032473–TC-032479, TC-032482 | TC-032178: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-032194, TC-032197–TC-032199, TC-032227, TC-032230–TC-032232, TC-032256, TC-032259–TC-032261, TC-032274, TC-032293, TC-032296–TC-032298, TC-032321, TC-032324–TC-032326, TC-032349, TC-032352–TC-032354, TC-032376, TC-032379–TC-032381, TC-032405, TC-032408–TC-032410 | [TD-TC-032194.step2.timeout-reversal.json](<../full_run Nov 30/wells_fargo_direct_pinless_debit/test_data/TD-TC-032194.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.94 Wells Fargo PayPoint Debit (`wells_fargo_paypoint_debit`)

Authorizer code (Appendix C): 42 · Card Types sent: 011 (421) · 253 test cases, 453 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 7 | TC-030105, TC-030117, TC-030118, TC-030120, TC-030144, TC-030179, TC-030214 | [TD-TC-030105.step3.timeout-reversal.json](<../full_run Nov 30/wells_fargo_paypoint_debit/test_data/TD-TC-030105.step3.timeout-reversal.json>): `expected approved` → `not supported (ATL105 10.2.2: Time-out Reversal for debit Completion t` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 4 | TC-030110, TC-030149, TC-030184, TC-030219 | [TD-TC-030110.step3.totals.json](<../full_run Nov 30/wells_fargo_paypoint_debit/test_data/TD-TC-030110.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 1 | TC-030314 | [TD-TC-030314.json](<../full_run Nov 30/wells_fargo_paypoint_debit/test_data/TD-TC-030314.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 17 | TC-030082, TC-030090, TC-030100, TC-030121, TC-030129, TC-030139, TC-030156, TC-030164, TC-030174, TC-030191, TC-030199, TC-030209, TC-030313–TC-030319 | TC-030082: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 50 | TC-030016, TC-030019–TC-030021, TC-030034, TC-030037–TC-030039, TC-030052, TC-030055–TC-030057, TC-030070, TC-030073–TC-030075, TC-030080, TC-030081, TC-030102–TC-030107, TC-030109, TC-030110, TC-030141–TC-030146, TC-030148, TC-030149, TC-030176–TC-030181, TC-030183, TC-030184, TC-030211–TC-030216, TC-030218, TC-030219 | [TD-TC-030016.step2.timeout-reversal.json](<../full_run Nov 30/wells_fargo_paypoint_debit/test_data/TD-TC-030016.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.95 Wells Fargo PayPoint PINless POS Debit (`wells_fargo_paypoint_pinless_debit`)

Authorizer code (Appendix C): 42 · Card Types sent: 001 (193), 020 (171) · 279 test cases, 383 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-01 | PINless debit requests carry no Table 021, so they are not processed as PINless (3,293 also use Card Type 001 BUYPASS fleet) | High | 279 | TC-030320–TC-030625 | [TD-TC-030320.json](<../full_run Nov 30/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030320.json>): `Table 021 not sent; Card Type 001` → `Table 021 = 1 or 2 (device accepts PINless debit); Card Type as presen` |
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 6 | TC-030411–TC-030413, TC-030415, TC-030417, TC-030419 | [TD-TC-030411.json](<../full_run Nov 30/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030411.json>): `expected approved` → `not supported for this card program (ATL105 10.3.2)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 27 | TC-030504–TC-030531, TC-030580–TC-030582 | [TD-TC-030504.json](<../full_run Nov 30/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030504.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-08 | PINless debit tests key the card (entry mode 01 / 79) | High | 62 | TC-030448–TC-030502, TC-030574–TC-030579, TC-030590, TC-030591, TC-030599, TC-030600, TC-030606, TC-030607, TC-030613, TC-030614 | [TD-TC-030448.json](<../full_run Nov 30/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030448.json>): `011` → `card swiped (90/80), dipped (05) or tapped (07/91) - 10.3.1; no manual` |
| DF-10 | Follow-on step repeats the keyed MMYY expiry instead of YYMM | Medium | 64 | TC-030332, TC-030333, TC-030337–TC-030342, TC-030364, TC-030365, TC-030370–TC-030375, TC-030394, TC-030395, TC-030399–TC-030404, TC-030431, TC-030432, TC-030436–TC-030441, TC-030459, TC-030460, TC-030464–TC-030469, TC-030487, TC-030488, TC-030492–TC-030497, TC-030515, TC-030516, TC-030519–TC-030524, TC-030543, TC-030544, TC-030548–TC-030553 | [TD-TC-030332.step2.timeout-reversal.json](<../full_run Nov 30/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030332.step2.timeout-reversal.json>): `1128` → `A value that meets: Follow-on transaction: expiry as YYMM only (origin` |
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 55 | TC-030332, TC-030333, TC-030337–TC-030343, TC-030364, TC-030365, TC-030370–TC-030376, TC-030394, TC-030395, TC-030399–TC-030405, TC-030431, TC-030432, TC-030436–TC-030442, TC-030543, TC-030544, TC-030548–TC-030554, TC-030561, TC-030565, TC-030569, TC-030572, TC-030584, TC-030616–TC-030622 | [TD-TC-030332.step1.purchase.json](<../full_run Nov 30/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030332.step1.purchase.json>): `1128` → `A value that meets: AN, variable length 51.` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 32 | TC-030321, TC-030327, TC-030328, TC-030334, TC-030353, TC-030359, TC-030360, TC-030366, TC-030383, TC-030390, TC-030396, TC-030420, TC-030427, TC-030433, TC-030448, TC-030455, TC-030461, TC-030476, TC-030483, TC-030489, TC-030504, TC-030511, TC-030517, TC-030532, TC-030539, TC-030545, TC-030616–TC-030622, TC-030625 | TC-030321: `stored credential POS Entry Mode value of '10'` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 33 | TC-030337, TC-030340–TC-030342, TC-030370, TC-030373–TC-030375, TC-030399, TC-030402–TC-030404, TC-030417, TC-030436, TC-030439–TC-030441, TC-030464, TC-030467–TC-030469, TC-030492, TC-030495–TC-030497, TC-030519, TC-030522–TC-030524, TC-030548, TC-030551–TC-030553 | [TD-TC-030337.step2.timeout-reversal.json](<../full_run Nov 30/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030337.step2.timeout-reversal.json>): `(empty)` → `terminal local date/time (should also be sent on Debit Cancellation an` |

### A.96 Western States EBT Association EBT (`western_states_ebt_association_ebt`)

Authorizer code (Appendix C): 65 · Card Types sent: 073 (547) · 365 test cases, 589 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-06 | Test expects approval for a transaction ATL105 does not support for the card program | High | 5 | TC-041316–TC-041318, TC-041320, TC-041321 | [TD-TC-041316.json](<../full_run Nov 30/western_states_ebt_association_ebt/test_data/TD-TC-041316.json>): `expected approved` → `not supported for this card program (ATL105 10.5.3)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 37 | TC-041421–TC-041453, TC-041538–TC-041544, TC-041574, TC-041575 | [TD-TC-041421.json](<../full_run Nov 30/western_states_ebt_association_ebt/test_data/TD-TC-041421.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 34 | TC-041210, TC-041216, TC-041217, TC-041225, TC-041247, TC-041253, TC-041254, TC-041262, TC-041283, TC-041290, TC-041298, TC-041322, TC-041329, TC-041337, TC-041355, TC-041362, TC-041370, TC-041388, TC-041395, TC-041403, TC-041421, TC-041428, TC-041436, TC-041454, TC-041461, TC-041469, TC-041617, TC-041619–TC-041626, TC-041628 | TC-041210: `stored credential POS Entry Mode value of '10'` |
| DF-17 | EBT negative test 'EBT Data Segment omitted → declined' is not an ATL105 rule | Medium | 1 | TC-041618 | TC-041618: `EBT Data Segment (segment 103) omitted where p.407 requires ` |

### A.97 WEX ISO Fleet (`wex_iso_fleet`)

Authorizer code (Appendix C): 57 · Card Types sent: 001 (582) · 379 test cases, 620 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 49 | TC-037860–TC-037891, TC-037978–TC-037989, TC-038040–TC-038047, TC-038116 | [TD-TC-037860.json](<../full_run Nov 30/wex_iso_fleet/test_data/TD-TC-037860.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-037934, TC-037947, TC-037960, TC-037973, TC-037986, TC-037998 | [TD-TC-037934.step3.totals.json](<../full_run Nov 30/wex_iso_fleet/test_data/TD-TC-037934.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-038105, TC-038112 | [TD-TC-038105.json](<../full_run Nov 30/wex_iso_fleet/test_data/TD-TC-038105.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 40 | TC-037721, TC-037728, TC-037737, TC-037760, TC-037767, TC-037768, TC-037776, TC-037793, TC-037800, TC-037801, TC-037809, TC-037826, TC-037833, TC-037834, TC-037842, TC-037859, TC-037866, TC-037867, TC-037875, TC-037892, TC-037899, TC-037900, TC-037908, TC-038099–TC-038110, TC-038112–TC-038116 | TC-037721: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-037757, TC-038120, TC-038129 | [TD-TC-037757.json](<../full_run Nov 30/wex_iso_fleet/test_data/TD-TC-037757.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-037925, TC-037929–TC-037934, TC-037942–TC-037947, TC-037955–TC-037960, TC-037968–TC-037973, TC-037981–TC-037986, TC-037993–TC-037998 | [TD-TC-037925.step2.completion.json](<../full_run Nov 30/wex_iso_fleet/test_data/TD-TC-037925.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 001 (BUYPASS fleet) sent; Appendix E has 059 Wright Express (WEX) - confirm for WEX ISO.

### A.98 WEX OTR Fleet Fleet (`wex_otr_fleet_fleet`)

Authorizer code (Appendix C): 81 · Card Types sent: 001 (515) · 349 test cases, 547 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 44 | TC-046777–TC-046808, TC-046895–TC-046906, TC-046936–TC-046938, TC-047007 | [TD-TC-046777.json](<../full_run Nov 30/wex_otr_fleet_fleet/test_data/TD-TC-046777.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 6 | TC-046851, TC-046864, TC-046877, TC-046890, TC-046903, TC-046915 | [TD-TC-046851.step3.totals.json](<../full_run Nov 30/wex_otr_fleet_fleet/test_data/TD-TC-046851.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 2 | TC-046996, TC-047003 | [TD-TC-046996.json](<../full_run Nov 30/wex_otr_fleet_fleet/test_data/TD-TC-046996.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 35 | TC-046637, TC-046644, TC-046653, TC-046677, TC-046684, TC-046693, TC-046710, TC-046717, TC-046726, TC-046743, TC-046750, TC-046759, TC-046776, TC-046783, TC-046792, TC-046809, TC-046816, TC-046825, TC-046990–TC-047001, TC-047003–TC-047007 | TC-046637: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-046674, TC-047011, TC-047020 | [TD-TC-046674.json](<../full_run Nov 30/wex_otr_fleet_fleet/test_data/TD-TC-046674.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 37 | TC-046842, TC-046846–TC-046851, TC-046859–TC-046864, TC-046872–TC-046877, TC-046885–TC-046890, TC-046898–TC-046903, TC-046910–TC-046915 | [TD-TC-046842.step2.completion.json](<../full_run Nov 30/wex_otr_fleet_fleet/test_data/TD-TC-046842.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

Card Type to confirm: 001 (BUYPASS fleet) sent; Appendix E lists 092 WEX OTR Card (Table Load list only) - confirm.

### A.99 Wright Express Fleet (`wright_express_fleet`)

Authorizer code (Appendix C): 72 · Card Types sent: 001 (800) · 525 test cases, 850 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-03 | Card Type of another program although Appendix E lists the program's own code | High | 523 | TC-043724–TC-044247, TC-044251–TC-044276 | [TD-TC-043724.json](<../full_run Nov 30/wright_express_fleet/test_data/TD-TC-043724.json>): `001` → `059 (Wright Express)` |
| DF-07 | Credential on File (entry mode 10) on programs other than Visa, MasterCard, Discover and Amex credit | High | 49 | TC-043935–TC-043966, TC-044079–TC-044090, TC-044154–TC-044161, TC-044254 | [TD-TC-043935.json](<../full_run Nov 30/wright_express_fleet/test_data/TD-TC-043935.json>): `101` → `entry mode 10 only for Visa, MasterCard, Discover and Amex credit (App` |
| DF-09 | Totals Request does not match the approved transactions of the flow | High | 8 | TC-044010, TC-044025, TC-044039, TC-044051, TC-044063, TC-044075, TC-044087, TC-044099 | [TD-TC-044010.step3.totals.json](<../full_run Nov 30/wright_express_fleet/test_data/TD-TC-044010.step3.totals.json>): `count 00001, amount 00000000, grand total 00000000` → `Count 00001, amount 00001500, grand total 00001500` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 51 | TC-043724, TC-043731, TC-043732, TC-043741, TC-043760, TC-043767, TC-043768, TC-043777, TC-043796, TC-043803, TC-043812, TC-043835, TC-043842, TC-043851, TC-043868, TC-043875, TC-043884, TC-043901, TC-043908, TC-043917, TC-043934, TC-043941, TC-043950, TC-043967, TC-043974, TC-043983, TC-044227–TC-044254 | TC-043724: `stored credential POS Entry Mode value of '10'` |
| DF-15 | Reversal / cancellation sent without the original's Approval Number | Medium | 3 | TC-043832, TC-044260, TC-044271 | [TD-TC-043832.json](<../full_run Nov 30/wright_express_fleet/test_data/TD-TC-043832.json>): `(empty)` → `Populate Approval Number.` |
| DF-18 | Local Date and Time (Element 49) not sent on captures and on debit time-out reversals / cancellations | Low | 53 | TC-044003–TC-044010, TC-044018–TC-044025, TC-044030, TC-044034–TC-044039, TC-044046–TC-044051, TC-044058–TC-044063, TC-044070–TC-044075, TC-044082–TC-044087, TC-044094–TC-044099 | [TD-TC-044003.step2.completion.json](<../full_run Nov 30/wright_express_fleet/test_data/TD-TC-044003.step2.completion.json>): `(empty)` → `local date/time of the preauthorized transaction (capture)` |

### A.100 Shared part: Data Element Validation (`data_element_validation`)

Authorizer code (Appendix C): - · Card Types sent: 041 (168), 020 (141), 001 (46), 040 (11), 073 (5), 011 (3), 080 (2) · 928 test cases, 927 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-11 | Card read from stripe / chip, but Card Discretionary Block Data holds only an expiry | Medium | 16 | TC-052707, TC-052708, TC-052733–TC-052735, TC-052738–TC-052740, TC-052789, TC-052790, TC-052814–TC-052819 | [TD-TC-052707.json](<../full_run Nov 30/data_element_validation/test_data/TD-TC-052707.json>): `0327` → `A value that meets: AN, variable length 51.` |
| DF-12 | Negative test also sends follow-on entry mode 02 on a new magnetic-stripe request (second rule broken) | Medium | 8 | TC-052713, TC-052714, TC-052723, TC-052728, TC-052733, TC-052738, TC-052743, TC-052748 | [TD-TC-052713.json](<../full_run Nov 30/data_element_validation/test_data/TD-TC-052713.json>): `021` → `901 (Table 005 of the approved test; 02 is only for a follow-on of a 9` |
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 756 | TC-009826–TC-009839, TC-009841–TC-009848, TC-009850–TC-009858, TC-009860–TC-009863, TC-009865–TC-009868, TC-009873–TC-009875, TC-009877–TC-009880, TC-009884–TC-009888, TC-009890–TC-009893, TC-009898–TC-009901, TC-009907–TC-009924, TC-009926–TC-009928, TC-009930–TC-009936, TC-009941–TC-009943, TC-009945–TC-009948, TC-009950–TC-009953, TC-009955–TC-009958, TC-009963–TC-009965, TC-009998–TC-010002, TC-010007–TC-010019, TC-010021–TC-010024, TC-010026–TC-010028, TC-010032–TC-010036, TC-010041–TC-010057, TC-010059–TC-010062, TC-010064–TC-010067, TC-010069–TC-010073, TC-010075–TC-010078, TC-010080–TC-010083, TC-010085–TC-010088, TC-010092–TC-010105, TC-010107–TC-010114, TC-010116–TC-010124, TC-010126–TC-010129, TC-010131–TC-010134, TC-010139–TC-010142, TC-010144–TC-010147, TC-010149–TC-010151, TC-010153–TC-010156, TC-010160–TC-010164, TC-010166–TC-010169, TC-010174–TC-010177, TC-010238–TC-010242, TC-010247–TC-010259, TC-010261–TC-010264, TC-010266–TC-010269, TC-010271–TC-010275, TC-010280–TC-010296, TC-010298–TC-010301, TC-010303–TC-010306, TC-010308–TC-010327, TC-010329–TC-010332, TC-010334–TC-010347, TC-010349–TC-010352, TC-010449, TC-010450, TC-010452–TC-010456, TC-010458–TC-010467, TC-010470, TC-010472–TC-052475, TC-052479–TC-052481, TC-052484–TC-052486, TC-052491–TC-052493, TC-052497–TC-052500, TC-052505–TC-052507, TC-052509–TC-052516, TC-052526–TC-052535, TC-052541–TC-052544, TC-052546–TC-052564, TC-052570–TC-052580, TC-052582–TC-052601, TC-052604–TC-052608, TC-052610–TC-052619, TC-052625–TC-052647, TC-052650–TC-052653, TC-052655–TC-052658, TC-052660–TC-052663, TC-052667–TC-052672, TC-052674–TC-052677, TC-052683–TC-052686, TC-052690–TC-052713, TC-052715, TC-052717–TC-052761, TC-052763–TC-052780, TC-052782–TC-052800, TC-052802–TC-052840 | TC-009826: `Segment Type: N max 3, fixed 105` |
| DF-16 | Test data does not meet the test case's own rule check | Low | 2 | TC-052759, TC-052760 | [TD-TC-052759.json](<../full_run Nov 30/data_element_validation/test_data/TD-TC-052759.json>): `Table 005 is not sent` → `Correct the test data (or the rule check) so that the assertion holds.` |

### A.101 Shared part: Terminal & Host Operations (`terminal_and_host_operations`)

Authorizer code (Appendix C): - · Card Types sent: 020 (1) · 199 test cases, 46 test data files

| ID | Defect | Severity | TCs | Test cases | Example |
|---|---|---|---:|---|---|
| DF-14 | ATL105 citations in the test cases are not word for word, on the wrong page or from another context | Low | 11 | TC-052846, TC-052859, TC-052872, TC-052877, TC-052896, TC-052899, TC-052908, TC-052919, TC-052948, TC-052986, TC-052989 | TC-052846: `Host 5 66 Pause 1 C Indicates that the device should pause I` |
