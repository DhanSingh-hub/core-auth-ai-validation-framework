<#
.SYNOPSIS
  Dependency-free PDF text extractor (Windows PowerShell 5.1 + embedded C# via Add-Type) for the
  BUYPASS ATL105 Message Format Specification 2026-5, plus Test-SpecQuote for machine-verifiable citations.

.DESCRIPTION
  - Parses the PDF directly: top-level "N G obj" objects, objects inside object streams (/Type/ObjStm),
    the page tree (/Pages -> /Kids, nested nodes, inherited /Resources), /Contents (single or array),
    FlateDecode (zlib header skipped, DeflateStream), /Length as direct or indirect reference.
  - Content-stream interpreter: q/Q/cm, BT/ET, Tf/Tc/Tw/Tz/TL/Ts, Td/TD/Tm/T*, Tj/TJ/'/", Do (Form XObjects),
    BMC/BDC/EMC (Artifact + /ActualText), BI/ID/EI skipping.
  - Text decoding: WinAnsiEncoding for simple fonts, /ToUnicode CMaps (bfchar/bfrange) for Type0/Identity-H
    (and any font that has one). Glyph widths (/Widths, /W, /DW) are used to compute positions, so newlines are
    inserted on baseline changes and spaces/tabs on horizontal gaps (TJ kerning, separate runs, tab stops).

.OUTPUTS (in -OutDir)
  <BaseName>_pages.txt        "--- PAGE N ---" + text of PDF page N (content-stream order), UTF-8 (no BOM).
                              Running header/footer lines come first on each page; table cells on one baseline are
                              separated by TAB, multi-line cells are emitted cell by cell.
  <BaseName>_pages_nosup.txt  same, with superscript footnote markers removed ("data1 sent" -> "data sent")
  <BaseName>_lines.tsv        one row per extracted line: page, line#, x0, y0, x1, fontSize, artifact, text
  <BaseName>_pagemeta.json    source SHA-256 + Info dict; per page: printed label, header/footer lines, quality counters
  <BaseName>_outline.tsv      PDF bookmarks: level, title, PDF page, printed label

.NOTES
  Add-Type compiles once per PowerShell process (type SpecPdfV1.*); start a new process after editing the C# part.
  Related: build-spec-index.ps1 (index markdown), validate-and-demo.ps1 (metrics + Test-SpecQuote demo).

.EXAMPLE
  powershell -NoProfile -ExecutionPolicy Bypass -File .\extract-pdf-text.ps1
.EXAMPLE
  . .\extract-pdf-text.ps1 -NoRun
  Test-SpecQuote -Quote 'Purpose: Identifies the assigned Approval Number.' -PdfPage 368 -ExpectedLabel '13-28'
#>
[CmdletBinding()]
param(
    [string]$PdfPath = 'C:\Users\FB1W4XP\OneDrive - Fiserv Corp\CoreAuth_Framework\core-auth-ai-validation-framework\regression-artifact-validator\specifications\ATL105\docs\specs\BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf',
    [string]$OutDir = $PSScriptRoot,
    [string]$BaseName = 'atl105_2026-5',
    [switch]$NoRun
)

$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrEmpty($OutDir)) { $OutDir = Split-Path -Parent $MyInvocation.MyCommand.Definition }
# Defaults used by Test-SpecQuote/Get-SpecPages (distinct names so dot-sourcing does not clash with caller variables).
$SpecDefaultPagesFile = Join-Path $OutDir "$($BaseName)_pages.txt"

$script:SpecPdfCSharp = @'
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.IO.Compression;
using System.Text;

namespace SpecPdfV1
{
    public sealed class PdfName { public readonly string V; public PdfName(string v) { V = v; } public override string ToString() { return "/" + V; } }
    public sealed class PdfRef { public readonly int Num; public readonly int Gen; public PdfRef(int n, int g) { Num = n; Gen = g; } public override string ToString() { return Num + " " + Gen + " R"; } }
    public sealed class PdfString { public readonly byte[] B; public readonly bool Hex; public PdfString(byte[] b, bool hex) { B = b; Hex = hex; } }
    public sealed class PdfKeyword { public readonly string V; public PdfKeyword(string v) { V = v; } public override string ToString() { return V; } }
    public sealed class PdfNull { public static readonly PdfNull I = new PdfNull(); private PdfNull() { } public override string ToString() { return "null"; } }
    public sealed class PdfStream { public Dictionary<string, object> Dict; public byte[] Raw; public int ObjNum; }
    public sealed class Marker
    {
        public readonly string N; private Marker(string n) { N = n; }
        public static readonly Marker ArrOpen = new Marker("["), ArrClose = new Marker("]"), DictOpen = new Marker("<<"), DictClose = new Marker(">>");
        public override string ToString() { return N; }
    }

    public sealed class Lexer
    {
        public static readonly Encoding Latin1 = Encoding.GetEncoding(28591);
        public readonly byte[] D; public int P; public readonly int End;
        public Lexer(byte[] d, int start, int end) { D = d; P = start; End = Math.Min(end, d.Length); }
        public static bool IsWs(int b) { return b == 0 || b == 9 || b == 10 || b == 12 || b == 13 || b == 32; }
        public static bool IsDelim(int b) { return b == '(' || b == ')' || b == '<' || b == '>' || b == '[' || b == ']' || b == '{' || b == '}' || b == '/' || b == '%'; }
        public static int HexVal(int c) { if (c >= '0' && c <= '9') return c - '0'; if (c >= 'a' && c <= 'f') return c - 'a' + 10; if (c >= 'A' && c <= 'F') return c - 'A' + 10; return -1; }

        public void SkipWs()
        {
            while (P < End)
            {
                byte b = D[P];
                if (IsWs(b)) { P++; continue; }
                if (b == '%') { while (P < End && D[P] != 10 && D[P] != 13) P++; continue; }
                break;
            }
        }

        public object Next()
        {
            SkipWs();
            if (P >= End) return null;
            byte b = D[P];
            switch (b)
            {
                case (byte)'[': P++; return Marker.ArrOpen;
                case (byte)']': P++; return Marker.ArrClose;
                case (byte)'{': P++; return new PdfKeyword("{");
                case (byte)'}': P++; return new PdfKeyword("}");
                case (byte)')': P++; return new PdfKeyword(")");
                case (byte)'(': P++; return ReadLiteral();
                case (byte)'/': P++; return ReadName();
                case (byte)'<':
                    if (P + 1 < End && D[P + 1] == '<') { P += 2; return Marker.DictOpen; }
                    P++; return ReadHex();
                case (byte)'>':
                    if (P + 1 < End && D[P + 1] == '>') { P += 2; return Marker.DictClose; }
                    P++; return new PdfKeyword(">");
            }
            int s = P;
            while (P < End && !IsWs(D[P]) && !IsDelim(D[P])) P++;
            if (P == s) { P++; return new PdfKeyword(Latin1.GetString(D, s, 1)); }
            string t = Latin1.GetString(D, s, P - s);
            char c0 = t[0];
            if ((c0 >= '0' && c0 <= '9') || c0 == '-' || c0 == '+' || c0 == '.')
            {
                double v;
                if (double.TryParse(t, NumberStyles.Float, CultureInfo.InvariantCulture, out v)) return v;
                string u = t.TrimStart('-', '+');
                if (double.TryParse(u, NumberStyles.Float, CultureInfo.InvariantCulture, out v)) return c0 == '-' ? -v : v;
                return 0.0;
            }
            return new PdfKeyword(t);
        }

        PdfString ReadLiteral()
        {
            var ms = new List<byte>(32);
            int depth = 1;
            while (P < End)
            {
                byte c = D[P++];
                if (c == '\\')
                {
                    if (P >= End) break;
                    byte e = D[P++];
                    switch (e)
                    {
                        case (byte)'n': ms.Add(10); break;
                        case (byte)'r': ms.Add(13); break;
                        case (byte)'t': ms.Add(9); break;
                        case (byte)'b': ms.Add(8); break;
                        case (byte)'f': ms.Add(12); break;
                        case (byte)'(': ms.Add((byte)'('); break;
                        case (byte)')': ms.Add((byte)')'); break;
                        case (byte)'\\': ms.Add((byte)'\\'); break;
                        case 13: if (P < End && D[P] == 10) P++; break;
                        case 10: break;
                        default:
                            if (e >= '0' && e <= '7')
                            {
                                int val = e - '0'; int n = 1;
                                while (n < 3 && P < End && D[P] >= '0' && D[P] <= '7') { val = val * 8 + (D[P] - '0'); P++; n++; }
                                ms.Add((byte)(val & 0xFF));
                            }
                            else ms.Add(e);
                            break;
                    }
                }
                else if (c == '(') { depth++; ms.Add(c); }
                else if (c == ')') { depth--; if (depth == 0) break; ms.Add(c); }
                else if (c == 13) { ms.Add(10); if (P < End && D[P] == 10) P++; }
                else ms.Add(c);
            }
            return new PdfString(ms.ToArray(), false);
        }

        PdfString ReadHex()
        {
            var ms = new List<byte>(16); int hi = -1;
            while (P < End)
            {
                byte c = D[P++];
                if (c == '>') break;
                int v = HexVal(c);
                if (v < 0) continue;
                if (hi < 0) hi = v; else { ms.Add((byte)(hi * 16 + v)); hi = -1; }
            }
            if (hi >= 0) ms.Add((byte)(hi * 16));
            return new PdfString(ms.ToArray(), true);
        }

        PdfName ReadName()
        {
            var sb = new StringBuilder();
            while (P < End && !IsWs(D[P]) && !IsDelim(D[P]))
            {
                byte c = D[P++];
                if (c == '#' && P + 1 < End && HexVal(D[P]) >= 0 && HexVal(D[P + 1]) >= 0) { sb.Append((char)(HexVal(D[P]) * 16 + HexVal(D[P + 1]))); P += 2; }
                else sb.Append((char)c);
            }
            return new PdfName(sb.ToString());
        }
    }

    public sealed class Parser
    {
        readonly Lexer L;
        public Parser(Lexer l) { L = l; }
        public object ParseObject(object tok, bool allowRefs)
        {
            if (tok == (object)Marker.ArrOpen)
            {
                var list = new List<object>();
                while (true)
                {
                    object t = L.Next();
                    if (t == null || t == (object)Marker.ArrClose) break;
                    list.Add(ParseObject(t, allowRefs));
                }
                return list;
            }
            if (tok == (object)Marker.DictOpen)
            {
                var dict = new Dictionary<string, object>();
                while (true)
                {
                    object t = L.Next();
                    if (t == null || t == (object)Marker.DictClose) break;
                    var key = t as PdfName;
                    if (key == null) continue;
                    object vt = L.Next();
                    if (vt == null || vt == (object)Marker.DictClose) { dict[key.V] = PdfNull.I; break; }
                    dict[key.V] = ParseObject(vt, allowRefs);
                }
                return dict;
            }
            if (tok is double)
            {
                double d = (double)tok;
                if (allowRefs && d >= 0 && d == Math.Floor(d))
                {
                    int save = L.P;
                    object t2 = L.Next();
                    if (t2 is double)
                    {
                        double g = (double)t2;
                        if (g >= 0 && g == Math.Floor(g))
                        {
                            var kw = L.Next() as PdfKeyword;
                            if (kw != null && kw.V == "R") return new PdfRef((int)d, (int)g);
                        }
                    }
                    L.P = save;
                }
                return d;
            }
            var k = tok as PdfKeyword;
            if (k != null)
            {
                if (k.V == "true") return true;
                if (k.V == "false") return false;
                if (k.V == "null") return PdfNull.I;
            }
            return tok;
        }
    }

    public sealed class PageInfo
    {
        public int Index; public int ObjNum;
        public Dictionary<string, object> Dict;
        public Dictionary<string, object> Resources;
        public double[] MediaBox;
    }

    public sealed class PdfDoc
    {
        public readonly byte[] Data;
        readonly Dictionary<int, int> topOffsets = new Dictionary<int, int>();
        readonly Dictionary<int, KeyValuePair<int, int>> inStm = new Dictionary<int, KeyValuePair<int, int>>();
        readonly Dictionary<int, object> cache = new Dictionary<int, object>();
        readonly Dictionary<int, byte[]> stmData = new Dictionary<int, byte[]>();
        readonly Dictionary<int, byte[]> decodedCache = new Dictionary<int, byte[]>();
        public int ObjStmCount, CompressedObjectCount;
        public Dictionary<string, object> Trailer;
        public Dictionary<string, object> Catalog;
        public readonly List<PageInfo> Pages = new List<PageInfo>();
        public readonly List<string> Warnings = new List<string>();

        public PdfDoc(byte[] data)
        {
            Data = data;
            ScanTopLevel();
            LoadObjStms();
            FindTrailerAndCatalog();
            if (Catalog != null)
            {
                object pagesRef;
                if (Catalog.TryGetValue("Pages", out pagesRef)) WalkPages(pagesRef, null, null, new HashSet<int>(), 0);
            }
        }

        public int TopLevelObjectCount { get { return topOffsets.Count; } }

        static bool IsDigit(byte b) { return b >= '0' && b <= '9'; }

        void ScanTopLevel()
        {
            byte[] d = Data; int n = d.Length;
            int i = 0;
            while (i < n)
            {
                byte c = d[i];
                // skip stream bodies so binary data cannot produce false "N G obj" hits
                if (c == 's' && i + 6 <= n && d[i + 1] == 't' && d[i + 2] == 'r' && d[i + 3] == 'e' && d[i + 4] == 'a' && d[i + 5] == 'm'
                    && (i == 0 || d[i - 1] != 'd') && (i + 6 == n || d[i + 6] == 13 || d[i + 6] == 10))
                {
                    int e = IndexOf(d, "endstream", i + 6);
                    if (e < 0) break;
                    i = e + 9; continue;
                }
                if (IsDigit(c) && (i == 0 || d[i - 1] == 10 || d[i - 1] == 13 || d[i - 1] == 32))
                {
                    int p = i; long num = 0;
                    while (p < n && IsDigit(d[p]) && num < 100000000) { num = num * 10 + (d[p] - '0'); p++; }
                    int s1 = p; while (p < n && (d[p] == 32 || d[p] == 13 || d[p] == 10 || d[p] == 9)) p++;
                    if (p > s1 && p < n && IsDigit(d[p]))
                    {
                        while (p < n && IsDigit(d[p])) p++;
                        int s2 = p; while (p < n && (d[p] == 32 || d[p] == 13 || d[p] == 10 || d[p] == 9)) p++;
                        if (p > s2 && p + 3 <= n && d[p] == 'o' && d[p + 1] == 'b' && d[p + 2] == 'j' && (p + 3 == n || Lexer.IsWs(d[p + 3]) || Lexer.IsDelim(d[p + 3])))
                        {
                            topOffsets[(int)num] = i;
                            i = p + 3; continue;
                        }
                    }
                    i = Math.Max(i + 1, s1); continue;
                }
                i++;
            }
        }

        public static int IndexOf(byte[] d, string pat, int from)
        {
            int m = pat.Length; byte f = (byte)pat[0];
            for (int i = Math.Max(0, from); i <= d.Length - m; i++)
            {
                if (d[i] != f) continue;
                int k = 1; while (k < m && d[i + k] == (byte)pat[k]) k++;
                if (k == m) return i;
            }
            return -1;
        }

        public static int LastIndexOf(byte[] d, string pat, int from)
        {
            int m = pat.Length;
            for (int i = Math.Min(from, d.Length - m); i >= 0; i--)
            {
                int k = 0; while (k < m && d[i + k] == (byte)pat[k]) k++;
                if (k == m) return i;
            }
            return -1;
        }

        void LoadObjStms()
        {
            var keys = new List<int>(topOffsets.Keys);
            foreach (int num in keys)
            {
                int off = topOffsets[num];
                int lim = Math.Min(Data.Length - off, 400);
                string head = Lexer.Latin1.GetString(Data, off, lim);
                int si = head.IndexOf("stream", StringComparison.Ordinal);
                if (si >= 0) head = head.Substring(0, si);
                if (head.IndexOf("/ObjStm", StringComparison.Ordinal) < 0) continue;
                var st = GetObject(num) as PdfStream;
                if (st == null) continue;
                var t = Get(st.Dict, "Type") as PdfName;
                if (t == null || t.V != "ObjStm") continue;
                byte[] dec;
                try { dec = DecodeStream(st); } catch (Exception ex) { Warnings.Add("ObjStm " + num + ": " + ex.Message); continue; }
                ObjStmCount++;
                stmData[num] = dec;
                int cnt = ToInt(Get(st.Dict, "N")); int first = ToInt(Get(st.Dict, "First"));
                var lx = new Lexer(dec, 0, Math.Min(first, dec.Length));
                for (int k = 0; k < cnt; k++)
                {
                    object a = lx.Next(); object b = lx.Next();
                    if (!(a is double) || !(b is double)) break;
                    int on = (int)(double)a; int oo = (int)(double)b;
                    if (!topOffsets.ContainsKey(on) && !inStm.ContainsKey(on)) { inStm[on] = new KeyValuePair<int, int>(num, first + oo); CompressedObjectCount++; }
                }
            }
        }

        void FindTrailerAndCatalog()
        {
            int pos = Data.Length;
            while (Catalog == null)
            {
                int t = LastIndexOf(Data, "trailer", pos - 1);
                if (t < 0) break;
                var lx = new Lexer(Data, t + 7, Data.Length);
                var dict = new Parser(lx).ParseObject(lx.Next(), true) as Dictionary<string, object>;
                if (dict != null && dict.ContainsKey("Root"))
                {
                    if (Trailer == null) Trailer = dict;
                    Catalog = Get(dict, "Root") as Dictionary<string, object>;
                }
                pos = t;
            }
            if (Catalog == null)
            {
                foreach (int num in new List<int>(topOffsets.Keys))
                {
                    var o = GetObject(num);
                    var st = o as PdfStream;
                    var dict = st != null ? st.Dict : o as Dictionary<string, object>;
                    if (dict == null) continue;
                    var type = Get(dict, "Type") as PdfName;
                    if (type == null) continue;
                    if (type.V == "XRef" && dict.ContainsKey("Root")) { Trailer = dict; Catalog = Get(dict, "Root") as Dictionary<string, object>; break; }
                    if (type.V == "Catalog") { Catalog = dict; break; }
                }
            }
            if (Catalog == null) Warnings.Add("Catalog not found");
        }

        void WalkPages(object nodeRef, Dictionary<string, object> inhRes, double[] inhMb, HashSet<int> seen, int depth)
        {
            if (depth > 64) return;
            var r = nodeRef as PdfRef;
            if (r != null) { if (seen.Contains(r.Num)) return; seen.Add(r.Num); }
            var node = Resolve(nodeRef) as Dictionary<string, object>;
            if (node == null) return;
            var type = Get(node, "Type") as PdfName;
            var res = Get(node, "Resources") as Dictionary<string, object> ?? inhRes;
            var mb = ToRect(Get(node, "MediaBox")) ?? inhMb;
            var kids = Get(node, "Kids") as List<object>;
            if ((type != null && type.V == "Pages") || (type == null && kids != null))
            {
                if (kids != null) foreach (var k in kids) WalkPages(k, res, mb, seen, depth + 1);
            }
            else
            {
                Pages.Add(new PageInfo { Index = Pages.Count, ObjNum = r != null ? r.Num : -1, Dict = node, Resources = res, MediaBox = mb ?? new double[] { 0, 0, 612, 792 } });
            }
        }

        public double[] ToRect(object o)
        {
            var a = o as List<object>;
            if (a == null || a.Count < 4) return null;
            var r = new double[4];
            for (int i = 0; i < 4; i++) r[i] = ToDouble(Resolve(a[i]));
            return r;
        }

        public object GetObject(int num)
        {
            object o;
            if (cache.TryGetValue(num, out o)) return o;
            cache[num] = PdfNull.I;
            try { o = LoadObject(num); }
            catch (Exception ex) { Warnings.Add("obj " + num + ": " + ex.Message); o = PdfNull.I; }
            cache[num] = o;
            return o;
        }

        object LoadObject(int num)
        {
            int off;
            if (topOffsets.TryGetValue(num, out off))
            {
                var lx = new Lexer(Data, off, Data.Length);
                lx.Next(); lx.Next(); lx.Next();
                var ps = new Parser(lx);
                object obj = ps.ParseObject(lx.Next(), true);
                var dict = obj as Dictionary<string, object>;
                if (dict != null)
                {
                    int save = lx.P;
                    var kw = lx.Next() as PdfKeyword;
                    if (kw != null && kw.V == "stream")
                    {
                        int p = lx.P;
                        if (p < Data.Length && Data[p] == 13) p++;
                        if (p < Data.Length && Data[p] == 10) p++;
                        int len = -1;
                        object lo = Get(dict, "Length");
                        if (lo is double) len = (int)(double)lo;
                        if (!(len >= 0 && p + len <= Data.Length && IsEndstreamAt(p + len)))
                        {
                            int e = IndexOf(Data, "endstream", p);
                            if (e < 0) e = Data.Length;
                            len = e - p;
                            while (len > 0 && (Data[p + len - 1] == 10 || Data[p + len - 1] == 13)) len--;
                        }
                        var raw = new byte[len];
                        Buffer.BlockCopy(Data, p, raw, 0, len);
                        return new PdfStream { Dict = dict, Raw = raw, ObjNum = num };
                    }
                    lx.P = save;
                }
                return obj;
            }
            KeyValuePair<int, int> loc;
            if (inStm.TryGetValue(num, out loc))
            {
                byte[] dec = stmData[loc.Key];
                var lx = new Lexer(dec, loc.Value, dec.Length);
                return new Parser(lx).ParseObject(lx.Next(), true);
            }
            return PdfNull.I;
        }

        bool IsEndstreamAt(int p)
        {
            while (p < Data.Length && Lexer.IsWs(Data[p])) p++;
            return p + 9 <= Data.Length && IndexOf(Data, "endstream", p) == p;
        }

        public object Resolve(object o)
        {
            int guard = 0;
            var r = o as PdfRef;
            while (r != null && guard++ < 32) { o = GetObject(r.Num); r = o as PdfRef; }
            return o;
        }

        public object Get(Dictionary<string, object> d, string key)
        {
            object v;
            if (d == null || !d.TryGetValue(key, out v)) return null;
            v = Resolve(v);
            return v is PdfNull ? null : v;
        }

        public static double ToDouble(object o) { return o is double ? (double)o : 0.0; }
        public static int ToInt(object o) { return o is double ? (int)(double)o : 0; }

        public byte[] DecodeStream(PdfStream st)
        {
            if (st.ObjNum > 0)
            {
                byte[] c;
                if (decodedCache.TryGetValue(st.ObjNum, out c)) return c;
            }
            byte[] data = st.Raw;
            object f = Get(st.Dict, "Filter");
            object parms = Get(st.Dict, "DecodeParms");
            var filters = new List<string>();
            var parmList = new List<object>();
            if (f is PdfName) { filters.Add(((PdfName)f).V); parmList.Add(parms); }
            else if (f is List<object>)
            {
                var fl = (List<object>)f; var pl = parms as List<object>;
                for (int i = 0; i < fl.Count; i++)
                {
                    var nm = Resolve(fl[i]) as PdfName;
                    if (nm != null) { filters.Add(nm.V); parmList.Add(pl != null && i < pl.Count ? Resolve(pl[i]) : null); }
                }
            }
            for (int i = 0; i < filters.Count; i++)
            {
                string fn = filters[i];
                if (fn == "FlateDecode" || fn == "Fl")
                {
                    data = Inflate(data);
                    var dp = parmList[i] as Dictionary<string, object>;
                    if (dp != null)
                    {
                        int pred = ToInt(Get(dp, "Predictor"));
                        if (pred >= 10)
                        {
                            int cols = dp.ContainsKey("Columns") ? ToInt(Get(dp, "Columns")) : 1;
                            int colors = dp.ContainsKey("Colors") ? ToInt(Get(dp, "Colors")) : 1;
                            int bpc = dp.ContainsKey("BitsPerComponent") ? ToInt(Get(dp, "BitsPerComponent")) : 8;
                            data = PngUnpredict(data, cols, colors, bpc);
                        }
                    }
                }
                else if (fn == "ASCIIHexDecode" || fn == "AHx")
                {
                    var lx = new Lexer(data, 0, data.Length);
                    var ms = new List<byte>(); int hi = -1;
                    for (int k = 0; k < data.Length; k++)
                    {
                        if (data[k] == '>') break;
                        int v = Lexer.HexVal(data[k]); if (v < 0) continue;
                        if (hi < 0) hi = v; else { ms.Add((byte)(hi * 16 + v)); hi = -1; }
                    }
                    if (hi >= 0) ms.Add((byte)(hi * 16));
                    data = ms.ToArray();
                }
                else
                {
                    // Image filters (DCTDecode etc.) are irrelevant for text extraction.
                    break;
                }
            }
            if (st.ObjNum > 0) decodedCache[st.ObjNum] = data;
            return data;
        }

        public static byte[] Inflate(byte[] raw)
        {
            int off = 0;
            if (raw.Length >= 2 && (raw[0] & 0x0F) == 8 && (((raw[0] << 8) | raw[1]) % 31) == 0) off = 2;
            using (var ms = new MemoryStream(raw, off, raw.Length - off))
            using (var ds = new DeflateStream(ms, CompressionMode.Decompress))
            using (var outMs = new MemoryStream())
            {
                var buf = new byte[65536]; int n;
                try { while ((n = ds.Read(buf, 0, buf.Length)) > 0) outMs.Write(buf, 0, n); }
                catch (InvalidDataException) { }
                return outMs.ToArray();
            }
        }

        static byte[] PngUnpredict(byte[] data, int columns, int colors, int bpc)
        {
            int bpp = Math.Max(1, colors * bpc / 8);
            int rowLen = (columns * colors * bpc + 7) / 8;
            var outp = new MemoryStream();
            var prev = new byte[rowLen];
            int p = 0;
            while (p + 1 + rowLen <= data.Length)
            {
                int ft = data[p++];
                var row = new byte[rowLen];
                Buffer.BlockCopy(data, p, row, 0, rowLen); p += rowLen;
                for (int i = 0; i < rowLen; i++)
                {
                    int left = i >= bpp ? row[i - bpp] : 0, up = prev[i], ul = i >= bpp ? prev[i - bpp] : 0;
                    switch (ft)
                    {
                        case 1: row[i] = (byte)(row[i] + left); break;
                        case 2: row[i] = (byte)(row[i] + up); break;
                        case 3: row[i] = (byte)(row[i] + ((left + up) >> 1)); break;
                        case 4:
                            int pa = Math.Abs(up - ul), pb = Math.Abs(left - ul), pc = Math.Abs(left + up - 2 * ul);
                            row[i] = (byte)(row[i] + ((pa <= pb && pa <= pc) ? left : (pb <= pc ? up : ul))); break;
                    }
                }
                outp.Write(row, 0, rowLen); prev = row;
            }
            return outp.ToArray();
        }

        public byte[] GetPageContent(PageInfo p)
        {
            object c = Get(p.Dict, "Contents");
            var ms = new MemoryStream();
            var st = c as PdfStream;
            if (st != null) { var d = DecodeStream(st); ms.Write(d, 0, d.Length); }
            var arr = c as List<object>;
            if (arr != null)
                foreach (var e in arr)
                {
                    var s2 = Resolve(e) as PdfStream;
                    if (s2 != null) { var d = DecodeStream(s2); ms.Write(d, 0, d.Length); ms.WriteByte(10); }
                }
            return ms.ToArray();
        }

        public static string DecodeTextString(PdfString s)
        {
            if (s == null) return "";
            var b = s.B;
            if (b.Length >= 2 && b[0] == 0xFE && b[1] == 0xFF) return Encoding.BigEndianUnicode.GetString(b, 2, b.Length - 2);
            if (b.Length >= 3 && b[0] == 0xEF && b[1] == 0xBB && b[2] == 0xBF) return Encoding.UTF8.GetString(b, 3, b.Length - 3);
            return Lexer.Latin1.GetString(b);
        }

        public bool HasPageLabels { get { return Catalog != null && Catalog.ContainsKey("PageLabels"); } }

        // Returns rows of [level, title, pdfPage(1-based, 0 = unresolved)]
        public List<string[]> GetOutline()
        {
            var res = new List<string[]>();
            var outlines = Get(Catalog, "Outlines") as Dictionary<string, object>;
            if (outlines == null) return res;
            var pageIdx = new Dictionary<int, int>();
            foreach (var p in Pages) if (p.ObjNum > 0) pageIdx[p.ObjNum] = p.Index;
            object first;
            if (outlines.TryGetValue("First", out first)) WalkOutline(first, 1, pageIdx, res, new HashSet<int>());
            return res;
        }

        void WalkOutline(object itemRef, int level, Dictionary<int, int> pageIdx, List<string[]> res, HashSet<int> seen)
        {
            object cur = itemRef; int guard = 0;
            while (cur != null && guard++ < 200000 && level < 50)
            {
                var r = cur as PdfRef;
                if (r != null && !seen.Add(r.Num)) break;
                var item = Resolve(cur) as Dictionary<string, object>;
                if (item == null) break;
                string title = DecodeTextString(Get(item, "Title") as PdfString);
                int page = DestPage(item, pageIdx);
                res.Add(new string[] { level.ToString(CultureInfo.InvariantCulture), title, page.ToString(CultureInfo.InvariantCulture) });
                object f;
                if (item.TryGetValue("First", out f)) WalkOutline(f, level + 1, pageIdx, res, seen);
                object nx;
                cur = item.TryGetValue("Next", out nx) ? nx : null;
            }
        }

        int DestPage(Dictionary<string, object> item, Dictionary<int, int> pageIdx)
        {
            object dest = Get(item, "Dest");
            if (dest == null)
            {
                var a = Get(item, "A") as Dictionary<string, object>;
                if (a != null) dest = Get(a, "D");
            }
            if (dest is PdfString || dest is PdfName) dest = LookupNamedDest(dest);
            var dd = dest as Dictionary<string, object>;
            if (dd != null) dest = Get(dd, "D");
            var arr = dest as List<object>;
            if (arr != null && arr.Count > 0)
            {
                var pr = arr[0] as PdfRef;
                int idx;
                if (pr != null && pageIdx.TryGetValue(pr.Num, out idx)) return idx + 1;
                if (arr[0] is double) return (int)(double)arr[0] + 1;
            }
            return 0;
        }

        object LookupNamedDest(object name)
        {
            string key = name is PdfName ? ((PdfName)name).V : Lexer.Latin1.GetString(((PdfString)name).B);
            var dests = Get(Catalog, "Dests") as Dictionary<string, object>;
            if (dests != null) { object v; if (dests.TryGetValue(key, out v)) return Resolve(v); }
            var names = Get(Catalog, "Names") as Dictionary<string, object>;
            var tree = names != null ? Get(names, "Dests") as Dictionary<string, object> : null;
            return tree != null ? SearchNameTree(tree, key, 0) : null;
        }

        object SearchNameTree(Dictionary<string, object> node, string key, int depth)
        {
            if (node == null || depth > 32) return null;
            var nm = Get(node, "Names") as List<object>;
            if (nm != null)
                for (int i = 0; i + 1 < nm.Count; i += 2)
                {
                    var s = Resolve(nm[i]) as PdfString;
                    if (s != null && Lexer.Latin1.GetString(s.B) == key) return Resolve(nm[i + 1]);
                }
            var kids = Get(node, "Kids") as List<object>;
            if (kids != null)
                foreach (var k in kids)
                {
                    var r = SearchNameTree(Resolve(k) as Dictionary<string, object>, key, depth + 1);
                    if (r != null) return r;
                }
            return null;
        }
    }

    public sealed class PdfFont
    {
        public string BaseFont = "", Subtype = "";
        public bool TwoByte;
        public int PuaKind;
        public Dictionary<int, string> ToUni;
        public int FirstChar; public double[] Widths; public double MissingWidth;
        public Dictionary<int, double> CidW; public double DW = 1000;
        static readonly string[] WinAnsi = BuildWinAnsi();

        static string[] BuildWinAnsi()
        {
            var enc = Encoding.GetEncoding(1252);
            var t = new string[256];
            for (int i = 0; i < 256; i++) t[i] = enc.GetString(new byte[] { (byte)i });
            t[0xA0] = " "; t[0xAD] = "-";
            return t;
        }

        public string Decode(int code)
        {
            string s;
            if (ToUni != null && ToUni.TryGetValue(code, out s)) return s;
            if (TwoByte) return "\uFFFD";
            return WinAnsi[code & 0xFF];
        }

        public double Width(int code)
        {
            if (TwoByte)
            {
                double w;
                if (CidW != null && CidW.TryGetValue(code, out w)) return w / 1000.0;
                return DW / 1000.0;
            }
            int i = code - FirstChar;
            if (Widths != null && i >= 0 && i < Widths.Length) return Widths[i] / 1000.0;
            return MissingWidth / 1000.0;
        }
    }

    public sealed class Seg { public string T; public double Fs, B; public bool Sep; }

    public sealed class TextLine
    {
        public readonly List<Seg> Segs = new List<Seg>();
        public double X0, Y0, X1, Y1, Fs;
        public string Artifact = "";
        string text, textNoSup;
        public int SuperscriptRuns;

        public void Add(string t, double fs, double b, bool sep) { Segs.Add(new Seg { T = t, Fs = fs, B = b, Sep = sep }); text = null; }
        public bool EndsWithSpace { get { return Segs.Count > 0 && Segs[Segs.Count - 1].T.EndsWith(" "); } }
        public void TrailingSpaceToTab()
        {
            var s = Segs[Segs.Count - 1];
            s.T = s.T.Substring(0, s.T.Length - 1) + "\t";
            text = null;
        }

        // Superscripts (e.g. footnote markers "data1", "R/O/C1") are short raised runs in a smaller font that touch
        // normal text; TextNoSup omits them so quotes typed without the marker can still be verified.
        void Build()
        {
            double dom = 0;
            foreach (var s in Segs) if (!s.Sep && s.T.Trim().Length > 0 && s.Fs > dom) dom = s.Fs;
            double baseB = 0;
            foreach (var s in Segs) if (!s.Sep && s.T.Trim().Length > 0 && s.Fs >= 0.95 * dom) { baseB = s.B; break; }
            int n = Segs.Count;
            var sup = new bool[n];
            for (int i = 0; i < n; i++)
            {
                var s = Segs[i];
                sup[i] = !s.Sep && s.T.Trim().Length > 0 && s.Fs < 0.8 * dom && s.B - baseB > 0.25 * dom;
            }
            var a = new StringBuilder(); var b = new StringBuilder();
            SuperscriptRuns = 0;
            int k = 0;
            while (k < n)
            {
                if (!sup[k]) { a.Append(Segs[k].T); b.Append(Segs[k].T); k++; continue; }
                int e = k; int len = 0;
                while (e < n && sup[e]) { len += Segs[e].T.Length; e++; }
                bool touchLeft = k > 0 && !Segs[k - 1].Sep && Segs[k - 1].T.Trim().Length > 0;
                bool touchRight = e < n && !Segs[e].Sep && Segs[e].T.Trim().Length > 0;
                for (int i = k; i < e; i++) a.Append(Segs[i].T);
                if (len <= 4 && (touchLeft || touchRight)) SuperscriptRuns++;
                else for (int i = k; i < e; i++) b.Append(Segs[i].T);
                k = e;
            }
            text = a.ToString(); textNoSup = b.ToString();
        }

        public string Text { get { if (text == null) Build(); return text; } }
        public string TextNoSup { get { if (text == null) Build(); return textNoSup; } }
    }

    public sealed class PageResult
    {
        public int Page; public double Width, Height;
        public readonly List<TextLine> Lines = new List<TextLine>();
        public readonly List<string> Warnings = new List<string>();
        public int GlyphCount, FormXObjects, SuperscriptRuns, InvisibleGlyphs, WhiteGlyphs, RotatedGlyphs;
        public string Text, TextNoSup;

        static string F(double v) { return v.ToString("0.##", CultureInfo.InvariantCulture); }

        public string ToTsv()
        {
            var sb = new StringBuilder();
            for (int i = 0; i < Lines.Count; i++)
            {
                var l = Lines[i];
                string t = l.Text.Trim();
                if (t.Length == 0) continue;
                sb.Append(Page).Append('\t').Append(i).Append('\t').Append(F(l.X0)).Append('\t').Append(F(l.Y0)).Append('\t')
                  .Append(F(l.X1)).Append('\t').Append(F(l.Fs)).Append('\t').Append(l.Artifact).Append('\t')
                  .Append(t.Replace("\t", "  ")).Append('\n');
            }
            return sb.ToString();
        }
    }

    sealed class GState
    {
        public double[] Ctm = { 1, 0, 0, 1, 0, 0 };
        public PdfFont Font; public double Tfs = 0, Tc = 0, Tw = 0, Th = 1, TL = 0, Trise = 0;
        public int Tr = 0; public bool FillWhite;
        public GState Clone() { var g = (GState)MemberwiseClone(); g.Ctm = (double[])Ctm.Clone(); return g; }
    }

    sealed class McFrame { public string Tag = ""; public string ArtifactType = ""; public string ActualText; public bool ActualEmitted; }

    public sealed class TextExtractor
    {
        readonly PdfDoc doc;
        readonly Dictionary<int, PdfFont> fonts = new Dictionary<int, PdfFont>();
        // thresholds in units of font size
        public double SpaceGap = 0.15, TabGap = 1.0, LineShift = 0.5, BackJump = 1.0;

        PageResult page; TextLine cur;
        GState gs; Stack<GState> gstack;
        double[] tm, tlm;
        bool havePrev, lastWs; double pX1, pY1, pFs, pDx, pDy;
        List<McFrame> mc;
        HashSet<int> activeForms;

        public TextExtractor(PdfDoc d) { doc = d; }

        static double[] Identity() { return new double[] { 1, 0, 0, 1, 0, 0 }; }
        static double[] Mul(double[] a, double[] b)
        {
            return new double[] {
                a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
                a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
                a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5] };
        }
        static double Num(object o) { return o is double ? (double)o : 0.0; }
        static double[] Mat(List<object> a, int s)
        {
            var m = new double[6];
            for (int i = 0; i < 6; i++) m[i] = Num(a[s + i]);
            return m;
        }

        public PageResult ExtractPage(int index)
        {
            var pi = doc.Pages[index];
            page = new PageResult { Page = index + 1 };
            page.Width = pi.MediaBox[2] - pi.MediaBox[0]; page.Height = pi.MediaBox[3] - pi.MediaBox[1];
            cur = null; havePrev = false; lastWs = true;
            gs = new GState(); gstack = new Stack<GState>(); tm = Identity(); tlm = Identity();
            mc = new List<McFrame>(); activeForms = new HashSet<int>();
            try
            {
                byte[] content = doc.GetPageContent(pi);
                RunContent(content, pi.Resources, 0);
            }
            catch (Exception ex) { page.Warnings.Add("page: " + ex.Message); }
            var sb = new StringBuilder();
            var sb2 = new StringBuilder();
            foreach (var l in page.Lines)
            {
                string t = l.Text.Trim();
                if (t.Length == 0) continue;
                if (sb.Length > 0) { sb.Append('\n'); sb2.Append('\n'); }
                sb.Append(t);
                sb2.Append(l.TextNoSup.Trim());
                page.SuperscriptRuns += l.SuperscriptRuns;
            }
            page.Text = sb.ToString();
            page.TextNoSup = sb2.ToString();
            return page;
        }

        void RunContent(byte[] data, Dictionary<string, object> res, int depth)
        {
            var lx = new Lexer(data, 0, data.Length);
            var ps = new Parser(lx);
            var ops = new List<object>();
            while (true)
            {
                object t = lx.Next();
                if (t == null) break;
                var kw = t as PdfKeyword;
                if (kw == null || kw.V == "true" || kw.V == "false" || kw.V == "null") { ops.Add(ps.ParseObject(t, false)); continue; }
                try { Op(kw.V, ops, res, depth, lx); }
                catch (Exception ex) { page.Warnings.Add(kw.V + ": " + ex.Message); }
                ops.Clear();
            }
        }

        void Td(double tx, double ty)
        {
            tlm = Mul(new double[] { 1, 0, 0, 1, tx, ty }, tlm);
            tm = (double[])tlm.Clone();
        }

        void Op(string op, List<object> a, Dictionary<string, object> res, int depth, Lexer lx)
        {
            switch (op)
            {
                case "q": gstack.Push(gs.Clone()); break;
                case "Q": if (gstack.Count > 0) gs = gstack.Pop(); break;
                case "cm": if (a.Count >= 6) gs.Ctm = Mul(Mat(a, a.Count - 6), gs.Ctm); break;
                case "BT": tm = Identity(); tlm = Identity(); break;
                case "Tr": if (a.Count >= 1) gs.Tr = (int)Num(a[a.Count - 1]); break;
                case "g": if (a.Count >= 1) gs.FillWhite = Num(a[a.Count - 1]) >= 0.99; break;
                case "rg": if (a.Count >= 3) gs.FillWhite = Num(a[a.Count - 3]) >= 0.99 && Num(a[a.Count - 2]) >= 0.99 && Num(a[a.Count - 1]) >= 0.99; break;
                case "k": if (a.Count >= 4) gs.FillWhite = Num(a[a.Count - 4]) <= 0.01 && Num(a[a.Count - 3]) <= 0.01 && Num(a[a.Count - 2]) <= 0.01 && Num(a[a.Count - 1]) <= 0.01; break;
                case "cs": gs.FillWhite = false; break;
                case "sc":
                case "scn": if (a.Count == 1) gs.FillWhite = Num(a[0]) >= 0.99; else if (a.Count == 3) gs.FillWhite = Num(a[0]) >= 0.99 && Num(a[1]) >= 0.99 && Num(a[2]) >= 0.99; else gs.FillWhite = false; break;
                case "Tf": if (a.Count >= 2) { gs.Font = GetFont(res, a[a.Count - 2] as PdfName); gs.Tfs = Num(a[a.Count - 1]); } break;
                case "Tc": if (a.Count >= 1) gs.Tc = Num(a[a.Count - 1]); break;
                case "Tw": if (a.Count >= 1) gs.Tw = Num(a[a.Count - 1]); break;
                case "Tz": if (a.Count >= 1) gs.Th = Num(a[a.Count - 1]) / 100.0; break;
                case "TL": if (a.Count >= 1) gs.TL = Num(a[a.Count - 1]); break;
                case "Ts": if (a.Count >= 1) gs.Trise = Num(a[a.Count - 1]); break;
                case "Td": if (a.Count >= 2) Td(Num(a[a.Count - 2]), Num(a[a.Count - 1])); break;
                case "TD": if (a.Count >= 2) { gs.TL = -Num(a[a.Count - 1]); Td(Num(a[a.Count - 2]), Num(a[a.Count - 1])); } break;
                case "Tm": if (a.Count >= 6) { tlm = Mat(a, a.Count - 6); tm = (double[])tlm.Clone(); } break;
                case "T*": Td(0, -gs.TL); break;
                case "Tj": if (a.Count >= 1) Show(a[a.Count - 1] as PdfString); break;
                case "'": Td(0, -gs.TL); if (a.Count >= 1) Show(a[a.Count - 1] as PdfString); break;
                case "\"":
                    if (a.Count >= 3) { gs.Tw = Num(a[a.Count - 3]); gs.Tc = Num(a[a.Count - 2]); }
                    Td(0, -gs.TL);
                    if (a.Count >= 1) Show(a[a.Count - 1] as PdfString);
                    break;
                case "TJ":
                    if (a.Count >= 1)
                    {
                        var arr = a[a.Count - 1] as List<object>;
                        if (arr != null)
                            foreach (var e in arr)
                            {
                                var s = e as PdfString;
                                if (s != null) Show(s);
                                else if (e is double)
                                {
                                    double tx = -(double)e / 1000.0 * gs.Tfs * gs.Th;
                                    tm[4] += tx * tm[0]; tm[5] += tx * tm[1];
                                }
                            }
                    }
                    break;
                case "Do": if (a.Count >= 1) DoXObject(res, a[a.Count - 1] as PdfName, depth); break;
                case "BMC": mc.Add(new McFrame { Tag = a.Count > 0 && a[0] is PdfName ? ((PdfName)a[0]).V : "" }); break;
                case "BDC": BeginMarked(a, res); break;
                case "EMC": if (mc.Count > 0) mc.RemoveAt(mc.Count - 1); break;
                case "BI": SkipInlineImage(lx); break;
            }
        }

        void BeginMarked(List<object> a, Dictionary<string, object> res)
        {
            var f = new McFrame();
            if (a.Count > 0 && a[0] is PdfName) f.Tag = ((PdfName)a[0]).V;
            Dictionary<string, object> props = null;
            if (a.Count > 1)
            {
                props = a[1] as Dictionary<string, object>;
                var pn = a[1] as PdfName;
                if (props == null && pn != null && res != null)
                {
                    var pr = doc.Get(res, "Properties") as Dictionary<string, object>;
                    if (pr != null) props = doc.Get(pr, pn.V) as Dictionary<string, object>;
                }
            }
            if (props != null)
            {
                var at = doc.Get(props, "ActualText") as PdfString;
                if (at != null) f.ActualText = PdfDoc.DecodeTextString(at);
                if (f.Tag == "Artifact")
                {
                    var st = doc.Get(props, "Subtype") as PdfName;
                    var ty = doc.Get(props, "Type") as PdfName;
                    f.ArtifactType = st != null ? st.V : (ty != null ? ty.V : "Artifact");
                }
            }
            if (f.Tag == "Artifact" && f.ArtifactType.Length == 0) f.ArtifactType = "Artifact";
            mc.Add(f);
        }

        string CurrentArtifact()
        {
            for (int i = mc.Count - 1; i >= 0; i--) if (mc[i].Tag == "Artifact") return mc[i].ArtifactType;
            return "";
        }

        McFrame ActualTextFrame()
        {
            for (int i = 0; i < mc.Count; i++) if (mc[i].ActualText != null) return mc[i];
            return null;
        }

        void SkipInlineImage(Lexer lx)
        {
            while (true)
            {
                object t = lx.Next();
                if (t == null) return;
                var kw = t as PdfKeyword;
                if (kw != null && kw.V == "ID") break;
            }
            int p = lx.P + 1;
            byte[] d = lx.D;
            while (p + 1 < lx.End)
            {
                if (d[p] == 'E' && d[p + 1] == 'I' && Lexer.IsWs(d[p - 1]) && (p + 2 >= lx.End || Lexer.IsWs(d[p + 2]))) { lx.P = p + 2; return; }
                p++;
            }
            lx.P = lx.End;
        }

        void DoXObject(Dictionary<string, object> res, PdfName name, int depth)
        {
            if (name == null || res == null || depth > 8) return;
            var xo = doc.Get(res, "XObject") as Dictionary<string, object>;
            if (xo == null) return;
            object refObj;
            if (!xo.TryGetValue(name.V, out refObj)) return;
            var st = doc.Resolve(refObj) as PdfStream;
            if (st == null) return;
            var sub = doc.Get(st.Dict, "Subtype") as PdfName;
            if (sub == null || sub.V != "Form") return;
            if (activeForms.Contains(st.ObjNum)) return;
            activeForms.Add(st.ObjNum);
            var fres = doc.Get(st.Dict, "Resources") as Dictionary<string, object> ?? res;
            double[] m = Identity();
            var marr = doc.Get(st.Dict, "Matrix") as List<object>;
            if (marr != null && marr.Count >= 6) { for (int i = 0; i < 6; i++) m[i] = PdfDoc.ToDouble(doc.Resolve(marr[i])); }
            byte[] data = doc.DecodeStream(st);
            var saveStack = gstack; var saveGs = gs.Clone(); var saveTm = tm; var saveTlm = tlm; int saveMc = mc.Count;
            gstack = new Stack<GState>();
            gs.Ctm = Mul(m, gs.Ctm);
            page.FormXObjects++;
            try { RunContent(data, fres, depth + 1); }
            finally
            {
                gstack = saveStack; gs = saveGs; tm = saveTm; tlm = saveTlm;
                while (mc.Count > saveMc) mc.RemoveAt(mc.Count - 1);
                activeForms.Remove(st.ObjNum);
            }
        }

        PdfFont GetFont(Dictionary<string, object> res, PdfName name)
        {
            if (name == null || res == null) return null;
            var fd = doc.Get(res, "Font") as Dictionary<string, object>;
            if (fd == null) return null;
            object fo;
            if (!fd.TryGetValue(name.V, out fo)) return null;
            var r = fo as PdfRef;
            PdfFont f;
            if (r != null && fonts.TryGetValue(r.Num, out f)) return f;
            f = LoadFont(doc.Resolve(fo) as Dictionary<string, object>);
            if (r != null) fonts[r.Num] = f;
            return f;
        }

        PdfFont LoadFont(Dictionary<string, object> d)
        {
            var f = new PdfFont();
            if (d == null) return f;
            var st = doc.Get(d, "Subtype") as PdfName; f.Subtype = st != null ? st.V : "";
            var bf = doc.Get(d, "BaseFont") as PdfName; f.BaseFont = bf != null ? bf.V : "";
            if (f.BaseFont.IndexOf("Symbol", StringComparison.OrdinalIgnoreCase) >= 0) f.PuaKind = 1;
            else if (f.BaseFont.IndexOf("Wingdings", StringComparison.OrdinalIgnoreCase) >= 0) f.PuaKind = 2;
            var tu = doc.Get(d, "ToUnicode") as PdfStream;
            if (tu != null) f.ToUni = ParseCMap(doc.DecodeStream(tu));
            if (f.Subtype == "Type0")
            {
                f.TwoByte = true;
                var dfs = doc.Get(d, "DescendantFonts") as List<object>;
                if (dfs != null && dfs.Count > 0)
                {
                    var cid = doc.Resolve(dfs[0]) as Dictionary<string, object>;
                    if (cid != null)
                    {
                        object dw = doc.Get(cid, "DW"); if (dw is double) f.DW = (double)dw;
                        var w = doc.Get(cid, "W") as List<object>;
                        if (w != null) f.CidW = ParseW(w);
                    }
                }
            }
            else
            {
                object fc = doc.Get(d, "FirstChar"); if (fc is double) f.FirstChar = (int)(double)fc;
                var ws = doc.Get(d, "Widths") as List<object>;
                if (ws != null) { f.Widths = new double[ws.Count]; for (int i = 0; i < ws.Count; i++) f.Widths[i] = PdfDoc.ToDouble(doc.Resolve(ws[i])); }
                var desc = doc.Get(d, "FontDescriptor") as Dictionary<string, object>;
                if (desc != null) { object mw = doc.Get(desc, "MissingWidth"); if (mw is double) f.MissingWidth = (double)mw; }
            }
            return f;
        }

        Dictionary<int, double> ParseW(List<object> w)
        {
            var m = new Dictionary<int, double>();
            int i = 0;
            while (i < w.Count)
            {
                object a = doc.Resolve(w[i]);
                if (!(a is double)) { i++; continue; }
                int c1 = (int)(double)a;
                if (i + 1 >= w.Count) break;
                object b = doc.Resolve(w[i + 1]);
                var arr = b as List<object>;
                if (arr != null) { for (int k = 0; k < arr.Count; k++) m[c1 + k] = PdfDoc.ToDouble(doc.Resolve(arr[k])); i += 2; }
                else if (b is double && i + 2 < w.Count)
                {
                    int c2 = (int)(double)b; double wv = PdfDoc.ToDouble(doc.Resolve(w[i + 2]));
                    for (int c = c1; c <= c2 && c - c1 < 70000; c++) m[c] = wv;
                    i += 3;
                }
                else break;
            }
            return m;
        }

        static int BytesToInt(byte[] b) { int v = 0; foreach (byte x in b) v = (v << 8) | x; return v; }

        static string DstString(object o)
        {
            var s = o as PdfString;
            if (s == null) return null;
            if (s.B.Length == 1) return ((char)s.B[0]).ToString();
            return Encoding.BigEndianUnicode.GetString(s.B);
        }

        public static Dictionary<int, string> ParseCMap(byte[] data)
        {
            var map = new Dictionary<int, string>();
            var lx = new Lexer(data, 0, data.Length);
            var ps = new Parser(lx);
            var ops = new List<object>();
            while (true)
            {
                object t = lx.Next();
                if (t == null) break;
                var kw = t as PdfKeyword;
                if (kw == null) { ops.Add(ps.ParseObject(t, false)); continue; }
                if (kw.V == "endbfchar")
                {
                    for (int i = 0; i + 1 < ops.Count; i += 2)
                    {
                        var src = ops[i] as PdfString; if (src == null) continue;
                        string dst = DstString(ops[i + 1]);
                        if (dst != null) map[BytesToInt(src.B)] = dst;
                    }
                }
                else if (kw.V == "endbfrange")
                {
                    for (int i = 0; i + 2 < ops.Count; i += 3)
                    {
                        var lo = ops[i] as PdfString; var hi = ops[i + 1] as PdfString;
                        if (lo == null || hi == null) continue;
                        int a = BytesToInt(lo.B), b = BytesToInt(hi.B);
                        if (b < a || b - a > 65535) continue;
                        var arr = ops[i + 2] as List<object>;
                        if (arr != null)
                        {
                            for (int c = a; c <= b && c - a < arr.Count; c++) { string dd = DstString(arr[c - a]); if (dd != null) map[c] = dd; }
                        }
                        else
                        {
                            var ds = ops[i + 2] as PdfString; if (ds == null || ds.B.Length == 0) continue;
                            for (int c = a; c <= b; c++)
                            {
                                byte[] nb = (byte[])ds.B.Clone();
                                int add = c - a, k = nb.Length - 1;
                                while (add > 0 && k >= 0) { int v = nb[k] + add; nb[k] = (byte)(v & 0xFF); add = v >> 8; k--; }
                                map[c] = nb.Length == 1 ? ((char)nb[0]).ToString() : Encoding.BigEndianUnicode.GetString(nb);
                            }
                        }
                    }
                }
                ops.Clear();
            }
            return map;
        }

        static bool IsWsString(string u)
        {
            if (u.Length == 0) return false;
            foreach (char c in u) if (!char.IsWhiteSpace(c)) return false;
            return true;
        }

        static string FixChars(string u, int puaKind)
        {
            if (u.Length == 0) return u;
            bool needs = false;
            foreach (char c in u) if (c < 0x20 || c == '\u00A0' || (c >= '\uF000' && c <= '\uF0FF') || c == '\u00AD') { needs = true; break; }
            if (!needs) return u;
            var sb = new StringBuilder(u.Length);
            foreach (char c in u)
            {
                if (c == '\u00A0') sb.Append(' ');
                else if (c == '\u00AD') sb.Append('-');
                else if (c == '\t') sb.Append(' ');
                else if (c < 0x20) { }
                else if (c >= '\uF000' && c <= '\uF0FF') sb.Append(MapSymbolPua(c, puaKind));
                else sb.Append(c);
            }
            return sb.ToString();
        }

        // Adobe Symbol encoding 0x20..0xFF ('\0' = undefined); Word maps Symbol-font glyphs to U+F020..U+F0FF.
        const string SymbolEnc =
            " !\u2200#\u2203%&\u220B()\u2217+,\u2212./0123456789:;<=>?" +
            "\u2245\u0391\u0392\u03A7\u0394\u0395\u03A6\u0393\u0397\u0399\u03D1\u039A\u039B\u039C\u039D\u039F" +
            "\u03A0\u0398\u03A1\u03A3\u03A4\u03A5\u03C2\u03A9\u039E\u03A8\u0396[\u2234]\u22A5_" +
            "\u203E\u03B1\u03B2\u03C7\u03B4\u03B5\u03C6\u03B3\u03B7\u03B9\u03D5\u03BA\u03BB\u03BC\u03BD\u03BF" +
            "\u03C0\u03B8\u03C1\u03C3\u03C4\u03C5\u03D6\u03C9\u03BE\u03C8\u03B6{|}\u223C\0" +
            "\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0" +
            "\u20AC\u03D2\u2032\u2264\u2044\u221E\u0192\u2663\u2666\u2665\u2660\u2194\u2190\u2191\u2192\u2193" +
            "\u00B0\u00B1\u2033\u2265\u00D7\u221D\u2202\u2022\u00F7\u2260\u2261\u2248\u2026\u23D0\u23AF\u21B5" +
            "\u2135\u2111\u211C\u2118\u2297\u2295\u2205\u2229\u222A\u2283\u2287\u2284\u2282\u2286\u2208\u2209" +
            "\u2220\u2207\u00AE\u00A9\u2122\u220F\u221A\u22C5\u00AC\u2227\u2228\u21D4\u21D0\u21D1\u21D2\u21D3" +
            "\u25CA\u2329\u00AE\u00A9\u2122\u2211\u239B\u239C\u239D\u23A1\u23A2\u23A3\u23A7\u23A8\u23A9\u23AA" +
            "\0\u232A\u222B\u2320\u23AE\u2321\u239E\u239F\u23A0\u23A4\u23A5\u23A6\u23AB\u23AC\u23AD\0";

        // Private-use code points emitted by Word for Symbol/Wingdings glyphs. puaKind: 1 = Symbol, 2 = Wingdings, 0 = other.
        static string MapSymbolPua(char c, int puaKind)
        {
            int b = c - 0xF000;
            if (puaKind == 1 && b >= 0x20 && b - 0x20 < SymbolEnc.Length && SymbolEnc[b - 0x20] != '\0') return SymbolEnc[b - 0x20].ToString();
            if (puaKind == 2)
            {
                switch (b)
                {
                    case 0x6C: return "\u25CF";
                    case 0x6E: return "\u25A0";
                    case 0x71: return "\u2751";
                    case 0x75: return "\u25C6";
                    case 0x76: return "\u2756";
                    case 0xA7: return "\u25AA";
                    case 0xA8: return "\u25FB";
                    case 0xD8: return "\u27A2";
                    case 0xE8: return "\u2794";
                    case 0xF0: return "\u21E8";
                    case 0xFB: return "\u2717";
                    case 0xFC: return "\u2713";
                    case 0xFE: return "\u2611";
                }
            }
            if (b == 0x20) return " ";
            if (puaKind == 0 && b > 0x20 && b < 0x7F) return ((char)b).ToString();
            return "\u2022";
        }

        void Show(PdfString s)
        {
            if (s == null) return;
            var f = gs.Font;
            if (f == null) return;
            byte[] b = s.B; int i = 0;
            var atf = ActualTextFrame();
            while (i < b.Length)
            {
                int code, nb;
                if (f.TwoByte && i + 1 < b.Length) { code = (b[i] << 8) | b[i + 1]; nb = 2; }
                else { code = b[i]; nb = 1; }
                i += nb;
                double w0 = f.Width(code);
                double[] M = Mul(tm, gs.Ctm);
                double sx = gs.Trise * M[2] + M[4], sy = gs.Trise * M[3] + M[5];
                double tx = (w0 * gs.Tfs + gs.Tc + ((nb == 1 && code == 32) ? gs.Tw : 0)) * gs.Th;
                double ex = sx + tx * M[0], ey = sy + tx * M[1];
                double dlen = Math.Sqrt(M[0] * M[0] + M[1] * M[1]);
                double dx = dlen > 1e-9 ? M[0] / dlen : 1, dy = dlen > 1e-9 ? M[1] / dlen : 0;
                double fs = Math.Abs(gs.Tfs) * Math.Sqrt(M[2] * M[2] + M[3] * M[3]);
                tm[4] += tx * tm[0]; tm[5] += tx * tm[1];
                string u;
                if (atf != null) { u = atf.ActualEmitted ? "" : atf.ActualText; atf.ActualEmitted = true; }
                else u = f.Decode(code);
                u = FixChars(u, f.PuaKind);
                if (u.Trim().Length > 0)
                {
                    if (gs.Tr == 3 || gs.Tr == 7) page.InvisibleGlyphs++;
                    else if (gs.FillWhite) page.WhiteGlyphs++;
                    if (Math.Abs(dy) > 0.05 || dx < 0) page.RotatedGlyphs++;
                }
                Emit(u, sx, sy, ex, ey, fs, dx, dy);
            }
        }

        void NewLine(double sx, double sy, double fs)
        {
            cur = new TextLine { X0 = sx, Y0 = sy, Fs = fs, Artifact = CurrentArtifact() };
            page.Lines.Add(cur);
            lastWs = true;
        }

        void Emit(string u, double sx, double sy, double ex, double ey, double fs, double dx, double dy)
        {
            if (fs < 0.01) fs = 0.01;
            bool ws = IsWsString(u);
            if (!havePrev || cur == null) NewLine(sx, sy, fs);
            else
            {
                double vx = sx - pX1, vy = sy - pY1;
                double along = vx * pDx + vy * pDy;
                double perp = -vx * pDy + vy * pDx;
                double dot = dx * pDx + dy * pDy;
                double mfs = Math.Max(fs, pFs);
                if (dot < 0.95 || Math.Abs(perp) > LineShift * mfs || along < -BackJump * mfs) NewLine(sx, sy, fs);
                else if (along > SpaceGap * Math.Min(fs, pFs) && !ws && u.Length > 0)
                {
                    bool tab = along > TabGap * mfs;
                    if (!lastWs) { cur.Add(tab ? "\t" : " ", fs, 0, true); lastWs = true; }
                    else if (tab && cur.EndsWithSpace) cur.TrailingSpaceToTab();
                }
            }
            if (u.Length > 0) { cur.Add(u, fs, -sx * dy + sy * dx, false); lastWs = ws; }
            cur.X1 = ex; cur.Y1 = ey;
            havePrev = true; pX1 = ex; pY1 = ey; pFs = fs; pDx = dx; pDy = dy;
            page.GlyphCount++;
        }
    }
}
'@

function Initialize-SpecPdfType {
    if (-not ('SpecPdfV1.TextExtractor' -as [type])) {
        Add-Type -TypeDefinition $script:SpecPdfCSharp -Language CSharp -ErrorAction Stop
    }
}

function Get-SpecPrintedLabel {
    # Footer label such as "12-6", "13-28", "E-4", "iii" - looked up in the bottom margin lines.
    param([object[]]$FooterLines)
    foreach ($fl in $FooterLines) {
        $t = ($fl -replace '\s+', ' ').Trim()
        $m = [regex]::Match($t, '(?:^|\s)(?:Page\s+)?((?:[A-Z]{1,2}|\d{1,2})-\d{1,3})\s*$')
        if ($m.Success) { return $m.Groups[1].Value }
        $m = [regex]::Match($t, '^(?:Page\s+)?((?:[A-Z]{1,2}|\d{1,2})-\d{1,3})(?:\s|$)')
        if ($m.Success) { return $m.Groups[1].Value }
        $m = [regex]::Match($t, '(?:^|\s)([ivxlc]{1,7})\s*$')
        if ($m.Success) { return $m.Groups[1].Value }
    }
    return ''
}

function Invoke-SpecPdfExtraction {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)][string]$PdfPath,
        [Parameter(Mandatory)][string]$OutDir,
        [string]$BaseName = 'atl105_2026-5',
        [double]$HeaderBandPt = 54,
        [double]$FooterBandPt = 54
    )
    Initialize-SpecPdfType
    if (-not (Test-Path -LiteralPath $OutDir)) { New-Item -ItemType Directory -Path $OutDir -Force | Out-Null }
    $sw = [Diagnostics.Stopwatch]::StartNew()
    $bytes = [IO.File]::ReadAllBytes($PdfPath)
    $doc = [SpecPdfV1.PdfDoc]::new($bytes)
    $tParse = $sw.Elapsed.TotalSeconds
    $ex = [SpecPdfV1.TextExtractor]::new($doc)
    $utf8 = New-Object Text.UTF8Encoding($false)
    $pagesSb = New-Object Text.StringBuilder
    $noSupSb = New-Object Text.StringBuilder
    $tsvSb = New-Object Text.StringBuilder
    [void]$tsvSb.Append("page`tline`tx0`ty0`tx1`tfontSize`tartifact`ttext`n")
    $meta = New-Object System.Collections.Generic.List[object]
    $warnings = New-Object System.Collections.Generic.List[string]
    for ($i = 0; $i -lt $doc.Pages.Count; $i++) {
        $r = $ex.ExtractPage($i)
        [void]$pagesSb.Append('--- PAGE ').Append($r.Page).Append(" ---`n")
        if ($r.Text.Length -gt 0) { [void]$pagesSb.Append($r.Text).Append("`n") }
        [void]$noSupSb.Append('--- PAGE ').Append($r.Page).Append(" ---`n")
        if ($r.TextNoSup.Length -gt 0) { [void]$noSupSb.Append($r.TextNoSup).Append("`n") }
        [void]$tsvSb.Append($r.ToTsv())
        foreach ($w in $r.Warnings) { $warnings.Add("p$($r.Page): $w") }
        $header = New-Object System.Collections.Generic.List[string]
        $footer = New-Object System.Collections.Generic.List[string]
        $footerByY = New-Object System.Collections.Generic.List[object]
        foreach ($l in $r.Lines) {
            $t = $l.Text.Trim()
            if ($t.Length -eq 0) { continue }
            # Word tags running heads/feet as /Artifact <</Type/Pagination/Subtype/Header|Footer>>; geometry is the fallback.
            if ($l.Artifact -eq 'Header' -or ($l.Artifact -eq '' -and $l.Y0 -ge ($r.Height - $HeaderBandPt))) { $header.Add($t) }
            elseif ($l.Artifact -eq 'Footer' -or ($l.Artifact -eq '' -and $l.Y0 -le $FooterBandPt)) { $footer.Add($t); $footerByY.Add([pscustomobject]@{ Y = $l.Y0; T = $t }) }
        }
        $footerBottomUp = @($footerByY | Sort-Object Y | ForEach-Object { $_.T })
        $txt = $r.Text
        $nonWs = ($txt -replace '\s', '').Length
        $bad = ([regex]::Matches($txt, "[\uFFFD\u0000-\u0008\u000E-\u001F\uE000-\uF8FF]")).Count
        $letters = ([regex]::Matches($txt, '[\p{L}\p{Nd}]')).Count
        $meta.Add([ordered]@{
            pdfPage      = $r.Page
            label        = (Get-SpecPrintedLabel -FooterLines $footerBottomUp)
            footerLabelText = if ($footerBottomUp.Count -gt 0) { $footerBottomUp[0] } else { '' }
            chars        = $txt.Length
            nonWsChars   = $nonWs
            lines        = ($txt -split "`n").Count
            glyphs       = $r.GlyphCount
            formXObjects = $r.FormXObjects
            superscriptRuns = $r.SuperscriptRuns
            invisibleGlyphs = $r.InvisibleGlyphs
            whiteFillGlyphs = $r.WhiteGlyphs
            rotatedGlyphs = $r.RotatedGlyphs
            badChars     = $bad
            alnumRatio   = if ($nonWs -gt 0) { [math]::Round($letters / $nonWs, 3) } else { 0 }
            headerLines  = $header.ToArray()
            footerLines  = $footer.ToArray()
        })
    }
    $tExtract = $sw.Elapsed.TotalSeconds
    $pagesPath = Join-Path $OutDir "$($BaseName)_pages.txt"
    [IO.File]::WriteAllText($pagesPath, $pagesSb.ToString(), $utf8)
    [IO.File]::WriteAllText((Join-Path $OutDir "$($BaseName)_pages_nosup.txt"), $noSupSb.ToString(), $utf8)
    [IO.File]::WriteAllText((Join-Path $OutDir "$($BaseName)_lines.tsv"), $tsvSb.ToString(), $utf8)
    $labelsByPage = @{}
    foreach ($m in $meta) { $labelsByPage[[int]$m.pdfPage] = $m.label }
    $outline = $doc.GetOutline()
    $oSb = New-Object Text.StringBuilder
    [void]$oSb.Append("level`ttitle`tpdfPage`tprintedLabel`n")
    foreach ($o in $outline) {
        $pg = [int]$o[2]
        $lab = if ($labelsByPage.ContainsKey($pg)) { $labelsByPage[$pg] } else { '' }
        [void]$oSb.Append($o[0]).Append("`t").Append(($o[1] -replace '[\t\r\n]+', ' ').Trim()).Append("`t").Append($pg).Append("`t").Append($lab).Append("`n")
    }
    [IO.File]::WriteAllText((Join-Path $OutDir "$($BaseName)_outline.tsv"), $oSb.ToString(), $utf8)
    $docInfo = [ordered]@{ pdfHeader = [Text.Encoding]::ASCII.GetString($bytes, 0, 8) }
    $infoDict = $doc.Get($doc.Trailer, 'Info')
    if ($infoDict -is [System.Collections.Generic.Dictionary[string, object]]) {
        foreach ($k in 'Title', 'Author', 'Subject', 'Creator', 'Producer', 'CreationDate', 'ModDate') {
            $v = $doc.Get($infoDict, $k)
            if ($v -is [SpecPdfV1.PdfString]) { $docInfo[$k] = [SpecPdfV1.PdfDoc]::DecodeTextString($v) }
        }
    }
    $info = [ordered]@{
        source             = $PdfPath
        sourceBytes        = $bytes.Length
        sourceSha256       = ([BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($bytes)) -replace '-', '')
        docInfo            = $docInfo
        pageCount          = $doc.Pages.Count
        topLevelObjects    = $doc.TopLevelObjectCount
        objectStreams      = $doc.ObjStmCount
        compressedObjects  = $doc.CompressedObjectCount
        hasPageLabels      = $doc.HasPageLabels
        outlineEntries     = $outline.Count
        parseSeconds       = [math]::Round($tParse, 2)
        extractSeconds     = [math]::Round($tExtract - $tParse, 2)
        docWarnings        = @($doc.Warnings)
        pageWarnings       = @($warnings | Select-Object -First 200)
        pages              = $meta
    }
    $json = $info | ConvertTo-Json -Depth 6
    [IO.File]::WriteAllText((Join-Path $OutDir "$($BaseName)_pagemeta.json"), $json, $utf8)
    $sw.Stop()
    [pscustomobject]@{
        PageCount       = $doc.Pages.Count
        HasPageLabels   = $doc.HasPageLabels
        OutlineEntries  = $outline.Count
        ParseSeconds    = [math]::Round($tParse, 2)
        ExtractSeconds  = [math]::Round($tExtract - $tParse, 2)
        TotalSeconds    = [math]::Round($sw.Elapsed.TotalSeconds, 2)
        Warnings        = $doc.Warnings.Count + $warnings.Count
        PagesFile       = $pagesPath
    }
}

# ---------------------------------------------------------------------------------------------
# Quote verification
# ---------------------------------------------------------------------------------------------
$script:SpecPageCache = @{}
$script:SpecMetaCache = @{}

function Get-SpecPages {
    param([string]$PagesFile = $SpecDefaultPagesFile)
    if ($script:SpecPageCache.ContainsKey($PagesFile)) { return $script:SpecPageCache[$PagesFile] }
    $raw = [IO.File]::ReadAllText($PagesFile, [Text.Encoding]::UTF8)
    $pages = @{}
    $ms = [regex]::Matches($raw, '(?m)^--- PAGE (\d+) ---\r?\n')
    for ($i = 0; $i -lt $ms.Count; $i++) {
        $start = $ms[$i].Index + $ms[$i].Length
        $end = if ($i + 1 -lt $ms.Count) { $ms[$i + 1].Index } else { $raw.Length }
        $pages[[int]$ms[$i].Groups[1].Value] = $raw.Substring($start, $end - $start)
    }
    $script:SpecPageCache[$PagesFile] = $pages
    return $pages
}

function Get-SpecPageMeta {
    param([string]$MetaFile = ($SpecDefaultPagesFile -replace '_pages\.txt$', '_pagemeta.json'))
    if ($script:SpecMetaCache.ContainsKey($MetaFile)) { return $script:SpecMetaCache[$MetaFile] }
    $meta = @{}
    if (Test-Path -LiteralPath $MetaFile) {
        $j = [IO.File]::ReadAllText($MetaFile, [Text.Encoding]::UTF8) | ConvertFrom-Json
        foreach ($p in $j.pages) { $meta[[int]$p.pdfPage] = $p }
    }
    $script:SpecMetaCache[$MetaFile] = $meta
    return $meta
}

function ConvertTo-SpecComparable {
    # Normalizes whitespace, line-end hyphenation, smart quotes/dashes and compatibility forms (NFKC: ligatures, nbsp).
    param([string]$Text, [switch]$DropLineEndHyphen)
    if ([string]::IsNullOrEmpty($Text)) { return '' }
    $t = $Text.Normalize([Text.NormalizationForm]::FormKC)
    $t = $t -replace "[\u2018\u2019\u201A\u201B\u2032\u00B4\u0060]", "'"
    $t = $t -replace "[\u201C\u201D\u201E\u201F\u2033]", '"'
    $t = $t -replace "[\u2010\u2011\u2012\u2013\u2014\u2015\u2212\u00AD]", '-'
    $t = $t -replace "[\u00A0\u2000-\u200A\u202F\u205F\u3000\t]", ' '
    $t = $t -replace "[\u200B\u200C\u200D\uFEFF]", ''
    if ($DropLineEndHyphen) { $t = $t -replace '(?<=\p{L})-[ ]*\r?\n[ ]*(?=\p{Ll})', '' }
    $t = $t -replace '(?<=\S)-[ ]*\r?\n[ ]*(?=\S)', '-'
    $t = $t -replace '\s+', ' '
    return $t.Trim()
}

function Remove-SpecPageFurniture {
    param([string]$Text, [object]$Meta)
    if ($null -eq $Meta) { return $Text }
    $lines = New-Object System.Collections.Generic.List[string]
    $lines.AddRange([string[]]($Text -split "\r?\n"))
    foreach ($f in @($Meta.headerLines) + @($Meta.footerLines)) {
        if ([string]::IsNullOrEmpty($f)) { continue }
        $idx = $lines.IndexOf([string]$f)
        if ($idx -ge 0) { $lines.RemoveAt($idx) }
    }
    return ($lines -join "`n")
}

function Find-SpecNormalized {
    # Returns @{ Mode; Index; PrefixLen } for the first normalization variant of $Text that contains the quote, else $null.
    param([string]$Text, [string]$Quote, [string]$Prefix = $null, [switch]$IgnoreCase)
    $cmp = if ($IgnoreCase) { [StringComparison]::OrdinalIgnoreCase } else { [StringComparison]::Ordinal }
    $qa = ConvertTo-SpecComparable $Quote
    $qb = ConvertTo-SpecComparable $Quote -DropLineEndHyphen
    foreach ($drop in @($false, $true)) {
        $p = ConvertTo-SpecComparable $Text -DropLineEndHyphen:$drop
        foreach ($q in @($qa, $qb)) {
            $i = $p.IndexOf($q, $cmp)
            if ($i -ge 0) {
                $pl = if ($null -ne $Prefix) { (ConvertTo-SpecComparable $Prefix -DropLineEndHyphen:$drop).Length } else { -1 }
                return @{ Mode = 'normalized'; Index = $i; PrefixLen = $pl; Evidence = $p.Substring([Math]::Max(0, $i - 40), [Math]::Min($p.Length - [Math]::Max(0, $i - 40), $q.Length + 80)) }
            }
        }
    }
    $ps = (ConvertTo-SpecComparable $Text) -replace ' ', ''
    $qs = $qa -replace ' ', ''
    $i = $ps.IndexOf($qs, $cmp)
    if ($i -ge 0) {
        $pl = if ($null -ne $Prefix) { ((ConvertTo-SpecComparable $Prefix) -replace ' ', '').Length } else { -1 }
        return @{ Mode = 'whitespace-insensitive'; Index = $i; PrefixLen = $pl; Evidence = $ps.Substring([Math]::Max(0, $i - 30), [Math]::Min($ps.Length - [Math]::Max(0, $i - 30), $qs.Length + 60)) }
    }
    return $null
}

function Test-SpecQuote {
    <#
    .SYNOPSIS
      Verifies that -Quote occurs word-for-word (after normalizing whitespace, line-end hyphenation, smart quotes/dashes,
      ligatures) on PDF page -PdfPage, or starts on that page and continues on the next one (running header/footer removed).
    .OUTPUTS
      PdfPage, PrintedLabel (e.g. "13-28"), Found, MatchType (normalized | normalized-nosup | whitespace-insensitive[-nosup]
      | case-mismatch | none), SpansNextPage, LabelMatches (when -ExpectedLabel is given), Evidence.
      "-nosup" = matched only after removing superscript footnote markers (e.g. "data1 sent" -> "data sent").
    #>
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)][string]$Quote,
        [Parameter(Mandatory)][int]$PdfPage,
        [string]$PagesFile = $SpecDefaultPagesFile,
        [string]$ExpectedLabel
    )
    $meta = Get-SpecPageMeta -MetaFile ($PagesFile -replace '_pages\.txt$', '_pagemeta.json')
    $label = if ($meta.ContainsKey($PdfPage)) { [string]$meta[$PdfPage].label } else { '' }
    $result = [ordered]@{ PdfPage = $PdfPage; PrintedLabel = $label; Found = $false; MatchType = 'none'; SpansNextPage = $false; LabelMatches = $null; Quote = $Quote; Evidence = '' }
    if ($PSBoundParameters.ContainsKey('ExpectedLabel')) { $result.LabelMatches = ($label -eq $ExpectedLabel) }
    if ((ConvertTo-SpecComparable $Quote).Length -eq 0) { $result.MatchType = 'empty-quote'; return [pscustomobject]$result }

    $variants = @(@{ Suffix = ''; File = $PagesFile })
    $noSupFile = $PagesFile -replace '_pages\.txt$', '_pages_nosup.txt'
    if ($noSupFile -ne $PagesFile -and (Test-Path -LiteralPath $noSupFile)) { $variants += @{ Suffix = '-nosup'; File = $noSupFile } }

    foreach ($ignoreCase in @($false, $true)) {
        foreach ($v in $variants) {
            $pages = Get-SpecPages -PagesFile $v.File
            if (-not $pages.ContainsKey($PdfPage)) { $result.MatchType = 'page-not-found'; return [pscustomobject]$result }
            $hit = Find-SpecNormalized -Text $pages[$PdfPage] -Quote $Quote -IgnoreCase:$ignoreCase
            $spans = $false
            if ($null -eq $hit -and $pages.ContainsKey($PdfPage + 1)) {
                $bodyA = (Remove-SpecPageFurniture -Text $pages[$PdfPage] -Meta $meta[$PdfPage]).TrimEnd()
                $bodyB = Remove-SpecPageFurniture -Text $pages[$PdfPage + 1] -Meta $meta[$PdfPage + 1]
                $hit = Find-SpecNormalized -Text ($bodyA + "`n" + $bodyB) -Quote $Quote -Prefix $bodyA -IgnoreCase:$ignoreCase
                if ($null -ne $hit -and $hit.Index -ge $hit.PrefixLen) { $hit = $null }
                $spans = ($null -ne $hit)
            }
            if ($null -ne $hit) {
                $result.Evidence = $hit.Evidence
                if ($ignoreCase) { $result.MatchType = 'case-mismatch'; return [pscustomobject]$result }
                $result.Found = $true
                $result.MatchType = $hit.Mode + $v.Suffix
                $result.SpansNextPage = $spans
                if ($spans -and $meta.ContainsKey($PdfPage + 1)) { $result.PrintedLabel = "$label..$([string]$meta[$PdfPage + 1].label)" }
                return [pscustomobject]$result
            }
        }
    }
    return [pscustomobject]$result
}

if (-not $NoRun) {
    $summary = Invoke-SpecPdfExtraction -PdfPath $PdfPath -OutDir $OutDir -BaseName $BaseName
    $summary
}
