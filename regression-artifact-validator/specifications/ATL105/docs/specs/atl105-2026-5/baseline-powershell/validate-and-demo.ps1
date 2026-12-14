<#
.SYNOPSIS
  Validates the extraction produced by extract-pdf-text.ps1 and demonstrates Test-SpecQuote.
  Writes atl105_2026-5_validation.txt next to this script.
#>
[CmdletBinding()]
param(
    [string]$Dir = $PSScriptRoot,
    [string]$BaseName = 'atl105_2026-5'
)
$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrEmpty($Dir)) { $Dir = Split-Path -Parent $MyInvocation.MyCommand.Definition }
. (Join-Path $Dir 'extract-pdf-text.ps1') -NoRun -OutDir $Dir -BaseName $BaseName

$out = New-Object System.Collections.Generic.List[string]
function Say([string]$s = '') { $out.Add($s); Write-Host $s }

$pages = Get-SpecPages
$meta = Get-SpecPageMeta
$info = [IO.File]::ReadAllText((Join-Path $Dir "$($BaseName)_pagemeta.json"), [Text.Encoding]::UTF8) | ConvertFrom-Json
$n = $pages.Count
$seq = (@(1..$n | Where-Object { $pages.ContainsKey($_) })).Count -eq $n

Say "== Extraction validation: $($info.source)"
Say "SHA-256 $($info.sourceSha256); parse $($info.parseSeconds) s, extract $($info.extractSeconds) s (C# compile adds ~5-15 s on first load)"
Say ("Page count: {0} (expected 730, sequential 1..N: {1}) -> {2}" -f $n, $seq, $(if ($n -eq 730 -and $seq) { 'PASS' } else { 'FAIL' }))
$p1 = $pages[1].Contains('2026-5')
Say ("Page 1 contains '2026-5': {0} -> {1}   [{2}]" -f $p1, $(if ($p1) { 'PASS' } else { 'FAIL' }), (($pages[1] -split "`n" | Where-Object { $_ -match '2026-5' }) -join ' / '))
$gt200 = @($info.pages | Where-Object { $_.chars -gt 200 }).Count
Say ("Pages with > 200 characters: {0}/{1} = {2:N1}%" -f $gt200, $n, (100.0 * $gt200 / $n))
Say ("Total characters: {0}; replacement/control/private-use characters: {1}; Catalog /PageLabels present: {2}" -f ($info.pages | Measure-Object chars -Sum).Sum, ($info.pages | Measure-Object badChars -Sum).Sum, $info.hasPageLabels)
Say ''
Say 'Pages that are empty or near-empty (body text after removing running header/footer):'
foreach ($p in 1..$n) {
    $body = (Remove-SpecPageFurniture -Text $pages[$p] -Meta $meta[$p]).Trim()
    if ($body.Length -lt 120) { Say ("  PDF p. {0} ({1}): {2} body chars: '{3}'" -f $p, $meta[$p].label, $body.Length, ($body -replace '\s+', ' ')) }
}
Say 'Pages flagged as possibly garbled (bad chars > 0 or alnum ratio < 0.30):'
foreach ($pm in $info.pages) {
    if ($pm.badChars -gt 0 -or ($pm.nonWsChars -gt 50 -and $pm.alnumRatio -lt 0.30)) { Say ("  PDF p. {0} ({1}): badChars={2} alnumRatio={3} first line: {4}" -f $pm.pdfPage, $pm.label, $pm.badChars, $pm.alnumRatio, (((Remove-SpecPageFurniture -Text $pages[[int]$pm.pdfPage] -Meta $pm) -split "`n" | Where-Object { $_.Trim() } | Select-Object -First 1))) }
}
Say ("Superscript runs (footnote markers etc.): {0} on {1} pages; white-filled glyphs (e.g. table headers on dark shading): {2}; Tr 3/7 invisible glyphs: {3}; rotated glyphs: {4} (pages {5})" -f `
    ($info.pages | Measure-Object superscriptRuns -Sum).Sum, @($info.pages | Where-Object { $_.superscriptRuns -gt 0 }).Count,
    ($info.pages | Measure-Object whiteFillGlyphs -Sum).Sum, ($info.pages | Measure-Object invisibleGlyphs -Sum).Sum,
    ($info.pages | Measure-Object rotatedGlyphs -Sum).Sum, (($info.pages | Where-Object { $_.rotatedGlyphs -gt 0 } | ForEach-Object { $_.pdfPage }) -join ','))
Say ''

Say '== Spot checks (verbatim lines from the extracted text, each re-verified with Test-SpecQuote)'
$spots = @(
    @{ What = 'Revision history (current)'; Page = 2; Label = 'i'; Lines = @('Changes Made to Ver. No. 2026-4', 'NA  12-72  Updated availability time for MasterCard') },
    @{ What = '12.1 Standard Message Data Segment'; Page = 223; Label = '12-6'; Lines = @('This section describes Data Segment No. 100, Standard Message Data Segment.', 'It is the only required data segment on all Financial Transaction Request messages.') },
    @{ What = 'Element 5 Approval Number'; Page = 368; Label = '13-28'; Lines = @('Number: 5 Name: Approval Number', 'Representation: Fixed length of six alphanumeric characters; space-filled') },
    @{ What = 'Appendix E card type codes'; Page = 521; Label = 'E-4'; Lines = @('020 Credit Credit', '073 EBT food stamps EBT') },
    @{ What = 'Appendix J POS entry mode codes'; Page = 638; Label = 'J-1'; Lines = @('A valid 3-digit Point-of-Service Entry Mode code has the following components:', '05 Integrated circuit card (ICC) read - CVV data reliable (used for EMV chip read)') }
)
foreach ($s in $spots) {
    Say ("-- {0}: PDF p. {1}, printed {2}" -f $s.What, $s.Page, $meta[$s.Page].label)
    foreach ($q in $s.Lines) {
        $r = Test-SpecQuote -Quote $q -PdfPage $s.Page -ExpectedLabel $s.Label
        Say ("   ""{0}""  -> Found={1} ({2}), label ok={3}" -f $q, $r.Found, $r.MatchType, $r.LabelMatches)
    }
}
Say ''

Say '== Test-SpecQuote demo: 3 true quotes, 2 false quotes'
$demo = @(
    @{ Expect = $true; Page = 368; Label = '13-28'; Quote = 'Purpose: Identifies the assigned Approval Number.' },
    @{ Expect = $true; Page = 2; Label = 'i'; Quote = "Updated availability time for Purchase Restriction Method functionality in sub-table '18' under table ID '49' in Appendix I" },
    @{ Expect = $true; Page = 97; Label = '10-18'; Quote = 'If any debit transaction requesting authorization for purchase with cashback is partially approved, then the partially approved amount will be for the purchase only' },
    @{ Expect = $false; Page = 368; Label = '13-28'; Quote = 'Purpose: Identifies the assigned Approval Code.' },
    @{ Expect = $false; Page = 369; Label = '13-29'; Quote = 'Purpose: Identifies the assigned Approval Number.' }
)
$sw = [Diagnostics.Stopwatch]::StartNew()
$ok = 0
foreach ($d in $demo) {
    $r = Test-SpecQuote -Quote $d.Quote -PdfPage $d.Page -ExpectedLabel $d.Label
    $pass = ($r.Found -eq $d.Expect)
    if ($pass) { $ok++ }
    Say ("[{0}] expected={1} Found={2} MatchType={3} SpansNextPage={4} PDF p. {5} printed {6}" -f $(if ($pass) { 'PASS' } else { 'FAIL' }), $d.Expect, $r.Found, $r.MatchType, $r.SpansNextPage, $r.PdfPage, $r.PrintedLabel)
    Say ("       quote: ""{0}""" -f $d.Quote)
}
Say ("Demo result: {0}/{1} as expected; {2:N0} ms per check" -f $ok, $demo.Count, ($sw.Elapsed.TotalMilliseconds / $demo.Count))
$extra = Test-SpecQuote -Quote 'Magnetic stripe read with partial track data sent to the host' -PdfPage 638
Say ("Extra (footnote marker omitted by the quoter): Found={0} MatchType={1}" -f $extra.Found, $extra.MatchType)
$extra2 = Test-SpecQuote -Quote 'identifies the assigned approval number.' -PdfPage 368
Say ("Extra (wrong letter case): Found={0} MatchType={1}" -f $extra2.Found, $extra2.MatchType)

[IO.File]::WriteAllLines((Join-Path $Dir "$($BaseName)_validation.txt"), $out, (New-Object Text.UTF8Encoding($false)))
