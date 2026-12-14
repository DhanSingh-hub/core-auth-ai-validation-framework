<#
.SYNOPSIS
  Builds atl105_2026-5_index.md (and atl105_2026-5_elements.tsv) from the outputs of extract-pdf-text.ps1:
  section -> PDF page / printed page label map, Chapter 13 data elements, revision-history table, page-label ranges.
  Every heading/element anchor is re-verified with Test-SpecQuote against the extracted page text.
.EXAMPLE
  powershell -NoProfile -ExecutionPolicy Bypass -File .\build-spec-index.ps1
#>
[CmdletBinding()]
param(
    [string]$Dir = $PSScriptRoot,
    [string]$BaseName = 'atl105_2026-5'
)
$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrEmpty($Dir)) { $Dir = Split-Path -Parent $MyInvocation.MyCommand.Definition }
. (Join-Path $Dir 'extract-pdf-text.ps1') -NoRun -OutDir $Dir -BaseName $BaseName

$check = [string][char]0x2713
$utf8 = New-Object Text.UTF8Encoding($false)
$pages = Get-SpecPages
$meta = Get-SpecPageMeta
$info = [IO.File]::ReadAllText((Join-Path $Dir "$($BaseName)_pagemeta.json"), [Text.Encoding]::UTF8) | ConvertFrom-Json
$lastPage = [int]$info.pageCount

function Label([int]$p) { if ($meta.ContainsKey($p)) { [string]$meta[$p].label } else { '' } }
function Cell([string]$s) { ($s -replace '\|', '\|' -replace '[\r\n\t]+', ' ').Trim() }
function Norm([string]$s) { ConvertTo-SpecComparable $s }

$labelToPages = @{}
foreach ($p in 1..$lastPage) {
    $l = Label $p
    if ($l) { if (-not $labelToPages.ContainsKey($l)) { $labelToPages[$l] = New-Object System.Collections.Generic.List[int] }; $labelToPages[$l].Add($p) }
}

# ---------------------------------------------------------------- outline (bookmarks)
$outline = New-Object System.Collections.Generic.List[object]
foreach ($line in [IO.File]::ReadAllLines((Join-Path $Dir "$($BaseName)_outline.tsv"), [Text.Encoding]::UTF8) | Select-Object -Skip 1) {
    $f = $line -split "`t"
    if ($f.Count -lt 3) { continue }
    $outline.Add([pscustomobject]@{ Level = [int]$f[0]; Title = $f[1]; Page = [int]$f[2]; Label = $f[3]; End = 0; EndLabel = ''; Verified = $false; Index = $outline.Count })
}

function Get-BodyLines([int]$p) {
    @((Remove-SpecPageFurniture -Text $pages[$p] -Meta $meta[$p]) -split "`n" | Where-Object { $_.Trim().Length -gt 0 })
}

function Test-HeadingAtTop([int]$p, [string]$title) {
    $body = Get-BodyLines $p
    if ($body.Count -eq 0) { return $false }
    $f = Norm $body[0]; $t = Norm $title
    if ($f.Length -lt 3) { return $false }
    return ($t.StartsWith($f) -or $f.StartsWith($t))
}

for ($i = 0; $i -lt $outline.Count; $i++) {
    $o = $outline[$i]
    $next = $null
    for ($j = $i + 1; $j -lt $outline.Count; $j++) { if ($outline[$j].Level -le $o.Level) { $next = $outline[$j]; break } }
    if ($null -eq $next) { $o.End = $lastPage }
    elseif (Test-HeadingAtTop $next.Page $next.Title) { $o.End = [Math]::Max($o.Page, $next.Page - 1) }
    else { $o.End = [Math]::Max($o.Page, $next.Page) }
    $o.EndLabel = Label $o.End
    $o.Verified = (Test-SpecQuote -Quote $o.Title -PdfPage $o.Page).Found
}

# ---------------------------------------------------------------- Chapter 13 data elements
$c13 = $outline | Where-Object { $_.Title -match '^13\.2\s' } | Select-Object -First 1
$c14 = $outline | Where-Object { $_.Title -match '^14\.\s' } | Select-Object -First 1
$elements = New-Object System.Collections.Generic.List[object]
foreach ($p in $c13.Page..($c14.Page - 1)) {
    $lines = @($pages[$p] -split "`n")
    for ($i = 0; $i -lt $lines.Count; $i++) {
        $m = [regex]::Match($lines[$i], '^Number:\s*(\d+)\s+Name:\s*(.*?)\s*$')
        if (-not $m.Success) { continue }
        $name = $m.Groups[2].Value
        $k = $i + 1
        while ($k -lt $lines.Count -and $k -le $i + 2 -and $lines[$k] -notmatch '^(Character Type|Representation|Purpose|Maximum Length)' -and $lines[$k].Trim().Length -lt 40) {
            $sep = if ($lines[$k].StartsWith('/') -or $name.EndsWith('-')) { '' } else { ' ' }
            $name = $name + $sep + $lines[$k].Trim(); $k++
        }
        $name = ($name -replace '\s+', ' ').Trim()
        $anchor = "Number: $($m.Groups[1].Value) Name: $name"
        $elements.Add([pscustomobject]@{ Number = [int]$m.Groups[1].Value; Name = $name; Page = $p; Label = (Label $p); Anchor = $anchor; Verified = (Test-SpecQuote -Quote $anchor -PdfPage $p).Found })
    }
}
$elemNums = @($elements | ForEach-Object { $_.Number })
$maxElem = ($elemNums | Measure-Object -Maximum).Maximum
$missingElems = @(1..$maxElem | Where-Object { $elemNums -notcontains $_ })
$dupElems = @($elements | Group-Object Number | Where-Object { $_.Count -gt 1 })
$etsv = New-Object Text.StringBuilder
[void]$etsv.Append("number`tname`tpdfPage`tprintedLabel`tanchorVerified`n")
foreach ($e in ($elements | Sort-Object Number, Page)) { [void]$etsv.Append("$($e.Number)`t$($e.Name)`t$($e.Page)`t$($e.Label)`t$($e.Verified)`n") }
[IO.File]::WriteAllText((Join-Path $Dir "$($BaseName)_elements.tsv"), $etsv.ToString(), $utf8)

# ---------------------------------------------------------------- current revision history table (from line geometry)
$cur = $outline | Where-Object { $_.Title -match '^Current Revision History' } | Select-Object -First 1
$prior = $outline | Where-Object { $_.Title -match '^Prior Revision History' } | Select-Object -First 1
$revPages = @($cur.Page..$prior.Page)
$tsvRows = New-Object System.Collections.Generic.List[object]
foreach ($l in [IO.File]::ReadAllLines((Join-Path $Dir "$($BaseName)_lines.tsv"), [Text.Encoding]::UTF8)) {
    $f = $l -split "`t", 8
    if ($f.Count -lt 8 -or $f[0] -notmatch '^\d+$') { continue }
    if ($revPages -notcontains [int]$f[0]) { continue }
    $tsvRows.Add([pscustomobject]@{ Page = [int]$f[0]; Line = [int]$f[1]; X0 = [double]$f[2]; Y0 = [double]$f[3]; Artifact = $f[6]; Text = $f[7] })
}
$rev = [ordered]@{ From = ''; To = ''; Released = ''; Rows = (New-Object System.Collections.Generic.List[object]) }
$colOld = $null; $colNew = $null; $colSum = $null; $topic = ''; $lastKind = ''; $row = $null; $inTable = $false
foreach ($r in $tsvRows) {
    if ($r.Artifact) { continue }
    $t = $r.Text.Trim()
    if ($t -match '^Prior Revision History') { break }
    if ($t -match '^Changes Made to Ver\. No\.\s*(\S+)') { $rev.From = $Matches[1]; continue }
    if ($t -match '^And Reflected in Ver\. No\.\s*(\S+)') { $rev.To = $Matches[1]; continue }
    if ($t -match '^Released\s+(.+)$' -and -not $inTable) { $rev.Released = $Matches[1]; continue }
    if ($t -eq 'Topic') { $inTable = $true; continue }
    if ($inTable -and $t -match '^\d{4}-\d+$') { if ($null -eq $colOld) { $colOld = $r.X0 } elseif ($null -eq $colNew -and [Math]::Abs($r.X0 - $colOld) -gt 5) { $colNew = $r.X0 }; continue }
    if ($t -eq 'P. No.') { continue }
    if ($t -eq 'Summary of Change') { $colSum = $r.X0; continue }
    if (-not $inTable -or $null -eq $colSum) { continue }
    if ($r.X0 -lt $colOld - 5) {
        if ($lastKind -ne 'topic') { $topic = $t } else { $topic = "$topic $t" }
        $lastKind = 'topic'
        continue
    }
    if ($r.X0 -lt $colSum - 5) {
        if ([Math]::Abs($r.X0 - $colOld) -le 5) {
            $parts = $t -split '\s{2,}', 3
            $row = [pscustomobject]@{ Topic = $topic; Old = $parts[0]; New = $(if ($parts.Count -gt 1) { $parts[1] } else { '' }); Summary = $(if ($parts.Count -gt 2) { $parts[2] } else { '' }); Page = $r.Page }
            $rev.Rows.Add($row)
        } elseif ($null -ne $row) { $row.New = ("$($row.New), $t").Trim(', ') }
        $lastKind = 'row'
        continue
    }
    if ($null -ne $row) {
        $sep = if ($row.Summary.EndsWith('-') -or $row.Summary.Length -eq 0) { '' } else { ' ' }
        $row.Summary = $row.Summary + $sep + $t
    }
    $lastKind = 'summary'
}
foreach ($row in $rev.Rows) {
    $targets = @()
    foreach ($lab in ($row.New -split '\s*,\s*')) { if ($labelToPages.ContainsKey($lab)) { $targets += $labelToPages[$lab] } }
    $row | Add-Member -NotePropertyName PdfPages -NotePropertyValue ($targets -join ', ')
    $row | Add-Member -NotePropertyName Verified -NotePropertyValue ((Test-SpecQuote -Quote $row.Summary -PdfPage $row.Page).Found)
}

# ---------------------------------------------------------------- page-label ranges
function RomanValue([string]$r) {
    $map = @{ i = 1; v = 5; x = 10; l = 50; c = 100 }; $total = 0; $prev = 0
    $chars = $r.ToLower().ToCharArray()
    for ($k = $chars.Count - 1; $k -ge 0; $k--) { $v = $map[[string]$chars[$k]]; if ($v -lt $prev) { $total -= $v } else { $total += $v; $prev = $v } }
    return $total
}
function LabelKey([string]$l) {
    if ($l -match '^([ivxlc]+)$') { return @('roman', (RomanValue $l)) }
    if ($l -match '^(.+)-(\d+)$') { return @($Matches[1], [int]$Matches[2]) }
    return @($l, -1)
}
$ranges = New-Object System.Collections.Generic.List[object]
$rs = $null
foreach ($p in 1..$lastPage) {
    $l = Label $p; $k = LabelKey $l
    if ($null -ne $rs -and $rs.Prefix -eq $k[0] -and $k[1] -eq $rs.LastNum + 1) { $rs.EndPage = $p; $rs.EndLabel = $l; $rs.LastNum = $k[1]; continue }
    $rs = [pscustomobject]@{ StartPage = $p; EndPage = $p; StartLabel = $l; EndLabel = $l; Prefix = $k[0]; LastNum = $k[1] }
    $ranges.Add($rs)
}

# ---------------------------------------------------------------- markdown
$sb = New-Object Text.StringBuilder
function W([string]$s = '') { [void]$sb.Append($s).Append("`n") }
function SectionTable($rows) {
    W '| Section (bookmark title, verbatim) | PDF pages | Printed labels | Heading verified on start page |'
    W '|---|---|---|---|'
    foreach ($o in $rows) {
        $indent = ('&nbsp;&nbsp;' * [Math]::Max(0, $o.Level - 1))
        $pp = if ($o.End -gt $o.Page) { "$($o.Page)-$($o.End)" } else { "$($o.Page)" }
        $ll = if ($o.End -gt $o.Page) { "$($o.Label) .. $($o.EndLabel)" } else { $o.Label }
        W ("| {0}{1} | {2} | {3} | {4} |" -f $indent, (Cell $o.Title), $pp, $ll, $(if ($o.Verified) { $check } else { 'NO' }))
    }
    W
}
function Sel([string]$regex) { @($outline | Where-Object { $_.Title -match $regex }) }

$di = $info.docInfo
W '# BUYPASS ATL105 Message Format Specifications - Version 2026-5 - Page / Section Index'
W
W "Generated $(Get-Date -Format 'yyyy-MM-dd HH:mm') by ``build-spec-index.ps1`` from the dependency-free extraction ``extract-pdf-text.ps1`` (PowerShell 5.1 + embedded C#)."
W
W '| Property | Value |'
W '|---|---|'
W "| Source PDF | ``$(Split-Path -Leaf $info.source)`` |"
W "| Size / SHA-256 | $($info.sourceBytes) bytes / ``$($info.sourceSha256)`` |"
W "| PDF header / Producer | $($di.pdfHeader) / $(Cell ([string]$di.Producer)) |"
W "| Title / Author | $(Cell ([string]$di.Title)) / $(Cell ([string]$di.Author)) |"
W "| Created / Modified | $($di.CreationDate) / $($di.ModDate) |"
W "| Pages | $($info.pageCount) |"
W "| Catalog /PageLabels | **$(if ($info.hasPageLabels) { 'present' } else { 'absent' })** - printed labels below come from the running footer (tagged ``/Artifact /Subtype /Footer``), not from PDF metadata |"
W "| Bookmarks (/Outlines) | $($info.outlineEntries) entries |"
W
W '## How to cite'
W
W '`ATL105 2026-5, PDF p. <n> (printed <label>): "<verbatim quote>"` - the PDF page number (1-730, as shown by any PDF viewer) is the unique key; the printed label is what is printed in the page footer. Verify with:'
W
W '```powershell'
W '. .\extract-pdf-text.ps1 -NoRun'
W "Test-SpecQuote -Quote 'Identifies the assigned Approval Number.' -PdfPage 368 -ExpectedLabel '13-28'"
W '```'
W
W 'Printed-label caveats: the cover (PDF p. 1) has no label; roman labels **i-xi are used twice** (revision history PDF pp. 2-21 = i-xx, table of contents PDF pp. 22-32 = i-xi); appendix footers read "Appendix E-4" (label recorded as `E-4`).'
W
W '### Printed label ranges'
W
W '| PDF pages | Printed labels |'
W '|---|---|'
foreach ($r in $ranges) {
    $lab = if (-not $r.StartLabel) { '(none - cover)' } elseif ($r.EndPage -gt $r.StartPage) { "$($r.StartLabel) .. $($r.EndLabel)" } else { $r.StartLabel }
    $pp = if ($r.EndPage -gt $r.StartPage) { "$($r.StartPage)-$($r.EndPage)" } else { "$($r.StartPage)" }
    W "| $pp | $lab |"
}
W

W "## Revision history: Changes made to Ver. No. $($rev.From) and reflected in Ver. No. $($rev.To)"
W
W "Released $($rev.Released). Source: PDF p. $($cur.Page) (printed $($cur.Label)), table ""Changes Made to Ver. No. $($rev.From) And Reflected in Ver. No. $($rev.To)"". The 2026-5 page column is printed; the resolved PDF page is added for convenience."
W
W '| # | Topic | 2026-4 P. No. | 2026-5 P. No. (printed) | 2026-5 PDF page | Summary of Change (verbatim) | Summary verified |'
W '|---|---|---|---|---|---|---|'
$n = 0
foreach ($row in $rev.Rows) { $n++; W ("| {0} | {1} | {2} | {3} | {4} | {5} | {6} |" -f $n, (Cell $row.Topic), (Cell $row.Old), (Cell $row.New), $row.PdfPages, (Cell $row.Summary), $(if ($row.Verified) { $check } else { 'NO' })) }
W

W '## Requested sections'
W
W 'Page ranges come from the PDF bookmarks; the end page is the page before the next heading of the same or higher level (or that page itself when the next heading starts mid-page).'
W
W '### Chapter 9 - End-of-Day Processing (incl. local and host totals)'
W
SectionTable (Sel '^9\.')
W '### 10.1 - Credit Card Processing Requirements (supported transaction types, track support, manual entry, AVS)'
W
SectionTable (Sel '^(10\. |10\.1(\s|\.))')
W '### Chapter 11 - Message Formats (message layouts)'
W
SectionTable (Sel '^11\.')
W '### Chapter 12 - Data Segment Formats (requested segments)'
W
SectionTable (Sel '^(12\. |12\.(1|6|10|20)\s)')
W '### Chapter 13 - Data Element Descriptions'
W
SectionTable (Sel '^13\.')
W '### Appendices E, G, I, J, T'
W
SectionTable (Sel '^Appendix (E|G|I|J|T)\.')

W "## Chapter 13 data elements (13.2, number order) - $($elements.Count) element headings"
W
W ("Parsed from the ""Number: N Name: X"" heading of each element description (PDF pp. {0}-{1}). Numbers without a heading in 13.2: {2}." -f $c13.Page, ($c14.Page - 1), ($missingElems -join ', '))
if ($dupElems.Count -gt 0) { W ("Number used by more than one heading: " + (($dupElems | ForEach-Object { "$($_.Name) (" + (($_.Group | ForEach-Object { "$($_.Name) p. $($_.Page)" }) -join '; ') + ')' }) -join ', ') + '.') }
W
W '| No. | Element name (verbatim) | PDF page | Printed label | Anchor verified |'
W '|---|---|---|---|---|'
foreach ($e in ($elements | Sort-Object Number, Page)) { W ("| {0} | {1} | {2} | {3} | {4} |" -f $e.Number, (Cell $e.Name), $e.Page, $e.Label, $(if ($e.Verified) { $check } else { 'NO' })) }
W
W '## Complete bookmark map'
W
$unverified = @($outline | Where-Object { -not $_.Verified })
if ($unverified.Count -gt 0) {
    W ('Bookmarks whose title text was not found on their target page (source-document artifacts): ' + (($unverified | ForEach-Object { """$($_.Title)"" -> PDF p. $($_.Page) ($($_.Label))" }) -join '; ') + '.')
    W
}
SectionTable $outline

W '## Source-document anomalies seen during extraction (quote them verbatim if cited)'
W
foreach ($p in 1..$lastPage) {
    foreach ($m in [regex]::Matches($pages[$p], 'Error! [^.\n]*\.')) { W ("- PDF p. {0} (printed {1}): broken Word cross-reference text ""{2}""" -f $p, (Label $p), $m.Value) }
}
foreach ($d in $dupElems) { W ("- Element number {0} heads two descriptions: {1}" -f $d.Name, (($d.Group | ForEach-Object { """$($_.Name)"" PDF p. $($_.Page) ($($_.Label))" }) -join ' and ')) }
W ("- Element numbers with no description heading in 13.2: {0}" -f ($missingElems -join ', '))
W '- PDF pp. 82, 158, 163 contain only the running header/footer (blank pages); PDF p. 700 (S-3) holds a figure whose text is drawn as vector outlines (not extractable as text).'

$mdPath = Join-Path $Dir "$($BaseName)_index.md"
[IO.File]::WriteAllText($mdPath, $sb.ToString(), $utf8)

[pscustomobject]@{
    IndexFile          = $mdPath
    OutlineEntries     = $outline.Count
    OutlineVerified    = @($outline | Where-Object Verified).Count
    Elements           = $elements.Count
    ElementsVerified   = @($elements | Where-Object Verified).Count
    MissingElementNos  = ($missingElems -join ',')
    RevisionRows       = $rev.Rows.Count
    RevisionVerified   = @($rev.Rows | Where-Object Verified).Count
    LabelRanges        = $ranges.Count
}
