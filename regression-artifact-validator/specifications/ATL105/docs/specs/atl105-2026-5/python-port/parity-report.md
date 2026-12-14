# ATL105 2026-5 text extraction - Python port parity report

Generated 2026-12-12T21:13:13+00:00 by `pdf_extract.py` 1.0.0 (Python 3.14.10) from `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf`.
Compared with `baseline-powershell/` (extract-pdf-text.ps1 + build-spec-index.ps1, PowerShell 5.1 + C#).

| Output | Compared | Result |
|---|---|---|
| atl105_2026-5_pages.txt | 730/730 pages identical, file bytes identical | identical |
| atl105_2026-5_pages_nosup.txt | 730/730 pages identical, file bytes identical | identical |
| atl105_2026-5_outline.tsv | 412 rows | identical |
| atl105_2026-5_elements.tsv | 232 rows | identical |
| printed page labels (atl105_2026-5_page_labels.json vs pagemeta) | 730/730 pages | identical |

Active text origin: **baseline-powershell**. Python build time: 80.4 s.

## Remaining differences

None - every output is byte-for-byte identical to the baseline.
