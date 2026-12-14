**To:** [Dev Team distribution list]  
**Cc:** [QA Lead]; [Project Manager]; [BA / SME Lead]  
**Subject:** Action Required: ATL105 Full Regression Run (Full-run-11_Dec) - 56 Confirmed Defects in Test Cases and Test Data

---

Dear Dev Team,

We have completed the independent validation of the **Full-run-11_Dec** delivery against the **BUYPASS Platform ATL105 Message Format Specifications, version 2026-5**. This email summarizes the confirmed defects. Please review them and plan corrective action. The detailed defect register is attached.

**1. Validation Scope**

| Item | Details |
|---|---|
| Delivery | Full-run-11_Dec - 99 Business Requirements (BRs), each validated separately |
| Volume validated | 22,352 test cases and 32,387 test data files (100% coverage) |
| Reference specification | BUYPASS Platform ATL105 Message Format Specifications 2026-5 (no other version or guide used) |
| Validation level | Request level - BRs, scenarios, test cases and test data (JSON) |
| Out of scope | Response codes and expected responses, wire conversion, coverage gaps, generator open items, and DEV readiness status by itself |
| Method | Rule checks on every test case and test data file. Each failure pattern was reviewed against the cited specification page. False positives were removed. |

**2. Summary of Findings**

| Metric | Result |
|---|---|
| Unique defects | **56** (40 test data, 16 test design, 0 BR / scenario) |
| Severity | **High 32**, Medium 22, Low 2 |
| Recurring vs. BR-specific | 47 defects recur across multiple BRs; 9 are specific to a single BR |
| BR-level defect entries | 1,288 across all 99 BRs (every BR has at least one defect) |
| Test cases affected | **21,757 of 22,352 (97.3%)** |

| Severity | Test data | Test design | Total |
|---|---:|---:|---:|
| High | 19 | 13 | 32 |
| Medium | 21 | 1 | 22 |
| Low | 0 | 2 | 2 |
| **Total** | **40** | **16** | **56** |

**3. Priority Defects (High severity, widest impact)**

| # | Defect ID | Defect | BRs | Test cases |
|---:|---|---|---:|---:|
| 1 | D-MSG-007 | Standard Message Data Segment length does not match its fields and separators | 78 | 19,302 |
| 2 | D-PRS-002 | Approval Number sent on an original purchase request | 78 | 9,692 |
| 3 | D-FLD-013 | Track 2 data is longer than 37 characters | 76 | 7,361 |
| 4 | D-EMV-003 | EMV Chip Data Length does not equal the byte length of EMV Chip Data | 28 | 3,300 |
| 5 | D-TOT-010 | Totals Request is sent without the merchant password | 80 | 3,177 |
| 6 | D-PRG-011 | PINless POS Debit test cases request cash back | 17 | 1,824 |
| 7 | D-PRS-004 | Cash back amount sent on Visa / MasterCard credit transactions | 2 | 1,241 |
| 8 | D-PRS-009 | Check Account Number does not carry the check's MICR data | 5 | 527 |
| 9 | D-VI-002 | Variable Information Length is not the 3-digit length of its Variable Information | 79 | 459 |
| 10 | D-FLD-010 | Moneris Data holds only a table ID instead of tag / length / data | 1 | 427 |

Four Medium-severity defects each affect more than 2,000 test cases. We recommend planning them alongside the High-severity items:

- **D-LIF-015**: Local Date and Local Time is sent on transactions that do not carry it (10,858 test cases).
- **D-PRD-009**: Fuel product amounts do not add up to the Fuel Purchase Amount (3,426 test cases).
- **D-EMV-011**: EMV Additional Information does not use indicator 001 with EMVYES or EMVNOT (2,434 test cases).
- **D-EMV-010**: EMV Card Sequence Number does not match tag 5F34 (2,399 test cases).

The attached register lists all 56 defects.

**4. Actions Requested**

1. Review each defect against the cited ATL105 2026-5 page. Each register entry includes:
   - the rule;
   - the verbatim specification quote and PDF page;
   - a worked example showing the actual and expected values;
   - the recommended fix.
2. Fix the 32 High-severity defects first, then the Medium and Low defects.
3. Fix the root cause in the generation logic or templates. Because 47 of the 56 defects recur across multiple BRs, one root-cause fix will correct every affected BR. Please avoid patching individual test cases.
4. Regenerate the affected test cases and test data. Share the corrected build with a change summary that maps each Defect ID to the fix applied.
5. Update the Status, Assigned To, Target Fix Date and Dev Comments columns in the attached register. Please return it by **[DD-MMM-YYYY]**.
6. If you disagree with a finding, reply with the Defect ID and the supporting specification reference so we can review it together.

When the corrected build is available, we will rerun the full validation and confirm closure of each defect.

**5. Notes**

- Test cases with a DEV readiness status (pending_sme, needs_client_input, requires_review or blocked_verification) were validated in the same way as all other test cases. The status is not reported as a defect, but it does not exempt a test case from a confirmed defect.
- A negative test is not reported for the violation it is designed to test.

**Attachments**

1. **Defect_Register_Full-run-11_Dec.csv**: the 56 unique defects. Each row includes the rule, specification reference and quote, worked example, recommended fix and tracking columns.
2. **Defect_Register_BR_Breakdown_Full-run-11_Dec.csv**: the 1,288 BR-level entries with the affected test case IDs. You can filter by BR, program, severity or Defect ID.
3. **Consolidated_Defect_Report.html**: the full consolidated report, including the complete test data for each worked example.
4. **Per-BR defect sheets** (99 BRs): available in the shared folder at [link / path].

Please let us know if you need clarification or a walkthrough of the findings.

Best regards,  
[Your Name]  
[Designation] | [Team]  
Fiserv  
[Phone / Email]
