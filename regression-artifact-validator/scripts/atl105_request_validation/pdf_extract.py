"""Pure-Python (standard library only) port of the ATL105 2026-5 PDF text extractor.

Faithful port of baseline-powershell/extract-pdf-text.ps1 (PowerShell 5.1 + embedded C#) and of the
Chapter 13 element index of build-spec-index.ps1. Output is byte-for-byte identical to the baseline:
pages.txt / pages_nosup.txt ("--- PAGE N ---", UTF-8 without BOM, LF), outline.tsv, elements.tsv and
page_labels.json (printed labels taken from the running footer).

Like the baseline, objects are located by scanning "N G obj" headers (later definitions win) and by reading
every /Type/ObjStm; the trailer comes from the last "trailer" keyword or, failing that, from the /Type/XRef
stream. Simple fonts without /ToUnicode are decoded with WinAnsi (the baseline ignores /Encoding
/Differences, so this port does too - anything else would break parity).

CLI (working directory RAV/scripts):
  python -m atl105_request_validation.pdf_extract build  --out <dir>
  python -m atl105_request_validation.pdf_extract parity --out <dir> [--promote]
  python -m atl105_request_validation.pdf_extract check
"""

import argparse
import difflib
import hashlib
import json
import math
import platform
import re
import shutil
import sys
import time
import unicodedata
import zlib
from datetime import datetime, timezone
from pathlib import Path

from .paths import SPEC_PDF, SPEC_PDF_SHA256, SPEC_TEXT_DIR

GENERATOR = "pdf_extract.py"
GENERATOR_VERSION = "1.0.0"
BASE_NAME = "atl105_2026-5"
BASELINE_DIR = SPEC_TEXT_DIR / "baseline-powershell"
PORT_DIR = SPEC_TEXT_DIR / "python-port"
MANIFEST_FILE = SPEC_TEXT_DIR / "source-manifest.json"
REPORT_NAME = "parity-report.md"
PAGES_NAME = BASE_NAME + "_pages.txt"
NOSUP_NAME = BASE_NAME + "_pages_nosup.txt"
OUTLINE_NAME = BASE_NAME + "_outline.tsv"
ELEMENTS_NAME = BASE_NAME + "_elements.tsv"
LABELS_NAME = BASE_NAME + "_page_labels.json"
PAGEMETA_NAME = BASE_NAME + "_pagemeta.json"
ACTIVE_FILES = (PAGES_NAME, NOSUP_NAME, OUTLINE_NAME, ELEMENTS_NAME, LABELS_NAME)

HEADER_BAND_PT = 54.0
FOOTER_BAND_PT = 54.0

# .NET Char.IsWhiteSpace / String.Trim() set and the .NET regex \s class (\f\n\r\t\v\x85\p{Z}).
NET_WS = ("\t\n\x0b\x0c\r \x85\xa0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a"
          "\u2028\u2029\u202f\u205f\u3000")
_S = r"[\t\n\x0b\x0c\r \x85\xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]"
_NS = r"[^\t\n\x0b\x0c\r \x85\xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]"
_ASTRAL = re.compile("[\U00010000-\U0010FFFF]")


def net_trim(s):
    return s.strip(NET_WS)


def is_ws_string(u):
    return bool(u) and not u.strip(NET_WS)


def utf16_len(s):
    """String.Length in .NET (UTF-16 code units)."""
    if s.isascii():
        return len(s)
    return len(s) + len(_ASTRAL.findall(s))


# ------------------------------------------------------------------------------------------ PDF objects
class Name(str):
    __slots__ = ()


class Kw(str):
    __slots__ = ()


class Ref:
    __slots__ = ("num", "gen")

    def __init__(self, num, gen):
        self.num = num
        self.gen = gen


class PStr:
    __slots__ = ("b", "hex")

    def __init__(self, b, hexform):
        self.b = b
        self.hex = hexform


class _Null:
    __slots__ = ()

    def __repr__(self):
        return "null"


NULL = _Null()


class Stream:
    __slots__ = ("dict", "raw", "objnum")

    def __init__(self, d, raw, objnum):
        self.dict = d
        self.raw = raw
        self.objnum = objnum


class _Marker:
    __slots__ = ("n",)

    def __init__(self, n):
        self.n = n

    def __repr__(self):
        return self.n


ARR_OPEN, ARR_CLOSE, DICT_OPEN, DICT_CLOSE = _Marker("["), _Marker("]"), _Marker("<<"), _Marker(">>")


def _num(o):
    return o if type(o) is float else 0.0


def _to_int(o):
    return int(o) if type(o) is float else 0


# ------------------------------------------------------------------------------------------ lexer
_WS_BYTES = frozenset(b"\x00\t\n\x0c\r ")
_DELIM_BYTES = frozenset(b"()<>[]{}/%")
_NUM_START = frozenset(b"0123456789+-.")
_TOKEN_RE = re.compile(
    rb"(?:[\x00\t\n\x0c\r ]+|%[^\r\n]*)*"
    rb"(?:(?P<reg>[^\x00\t\n\x0c\r ()<>\[\]{}/%]+)"
    rb"|/(?P<name>[^\x00\t\n\x0c\r ()<>\[\]{}/%]*)"
    rb"|(?P<lit>\((?:[^()\\]|\\.|\((?:[^()\\]|\\.)*\))*\))"
    rb"|(?P<litopen>\()"
    rb"|(?P<dopen><<)"
    rb"|(?P<hex><[^>]*>?)"
    rb"|(?P<dclose>>>)"
    rb"|(?P<punct>[\[\]{})>]))",
    re.S)
_TOKEN_MATCH = _TOKEN_RE.match
_NUM_RE = re.compile(rb"[+-]?(?:[0-9]+\.?[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")
_NONHEX_RE = re.compile(rb"[^0-9A-Fa-f]")
_NAMEHEX_RE = re.compile(rb"#([0-9A-Fa-f]{2})")
_ESC_RE = re.compile(rb"\\([0-7]{1,3}|\r\n?|\n|.)|\r\n?", re.S)
_ESC_MAP = {b"n": b"\n", b"r": b"\r", b"t": b"\t", b"b": b"\x08", b"f": b"\x0c",
            b"(": b"(", b")": b")", b"\\": b"\\"}
_KW_CACHE = {}
_NAME_CACHE = {}
_NUMBER_CACHE = {}


def _net_double(t):
    """double.TryParse(t, NumberStyles.Float, InvariantCulture) on .NET Framework; None when it fails."""
    if _NUM_RE.fullmatch(t) is None:
        return None
    v = float(t)
    if math.isinf(v):
        return None
    return v


def _parse_number(t):
    v = _NUMBER_CACHE.get(t)
    if v is not None:
        return v
    v = _net_double(t)
    if v is None:
        u = t.lstrip(b"-+")
        v = _net_double(u)
        if v is None:
            v = 0.0
        elif t[0] == 0x2D:
            v = -v
    if len(_NUMBER_CACHE) < 200000:
        _NUMBER_CACHE[t] = v
    return v


def _kw(raw):
    k = _KW_CACHE.get(raw)
    if k is None:
        k = Kw(raw.decode("latin-1"))
        if len(_KW_CACHE) < 50000:
            _KW_CACHE[raw] = k
    return k


def _name(raw):
    n = _NAME_CACHE.get(raw)
    if n is None:
        b = raw
        if b"#" in b:
            b = _NAMEHEX_RE.sub(lambda m: bytes((int(m.group(1), 16),)), b)
        n = Name(b.decode("latin-1"))
        if len(_NAME_CACHE) < 50000:
            _NAME_CACHE[raw] = n
    return n


def _esc_sub(m):
    g = m.group(1)
    if g is None:
        return b"\n"
    c = g[0]
    if 0x30 <= c <= 0x37:
        return bytes((int(g, 8) & 0xFF,))
    if c == 13 or c == 10:
        return b""
    return _ESC_MAP.get(g, g)


def _lit_bytes(content):
    if b"\\" not in content and b"\r" not in content:
        return content
    return _ESC_RE.sub(_esc_sub, content)


def _read_literal(d, p, end):
    """Lexer.ReadLiteral (C#), starting after '('."""
    out = bytearray()
    depth = 1
    while p < end:
        c = d[p]
        p += 1
        if c == 0x5C:
            if p >= end:
                break
            e = d[p]
            p += 1
            if e == 0x6E:
                out.append(10)
            elif e == 0x72:
                out.append(13)
            elif e == 0x74:
                out.append(9)
            elif e == 0x62:
                out.append(8)
            elif e == 0x66:
                out.append(12)
            elif e == 0x28 or e == 0x29 or e == 0x5C:
                out.append(e)
            elif e == 13:
                if p < end and d[p] == 10:
                    p += 1
            elif e == 10:
                pass
            elif 0x30 <= e <= 0x37:
                val = e - 0x30
                n = 1
                while n < 3 and p < end and 0x30 <= d[p] <= 0x37:
                    val = val * 8 + (d[p] - 0x30)
                    p += 1
                    n += 1
                out.append(val & 0xFF)
            else:
                out.append(e)
        elif c == 0x28:
            depth += 1
            out.append(c)
        elif c == 0x29:
            depth -= 1
            if depth == 0:
                break
            out.append(c)
        elif c == 13:
            out.append(10)
            if p < end and d[p] == 10:
                p += 1
        else:
            out.append(c)
    return bytes(out), p


def _hex_bytes(tok):
    content = tok[1:-1] if tok.endswith(b">") else tok[1:]
    h = _NONHEX_RE.sub(b"", content)
    if len(h) % 2:
        h += b"0"
    return bytes.fromhex(h.decode("ascii"))


class Lexer:
    """Lexer + Parser of the C# baseline (same token semantics, regex driven)."""
    __slots__ = ("d", "p", "end")

    def __init__(self, d, start, end):
        self.d = d
        self.p = start
        self.end = min(end, len(d))

    def next(self):
        m = _TOKEN_MATCH(self.d, self.p, self.end)
        if m is None:
            if self.p < self.end:
                self.p = self.end
            return None
        g = m.lastgroup
        self.p = m.end()
        if g == "reg":
            t = m.group(g)
            if t[0] in _NUM_START:
                return _parse_number(t)
            return _kw(t)
        if g == "name":
            return _name(m.group(g))
        if g == "lit":
            return PStr(_lit_bytes(m.group(g)[1:-1]), False)
        if g == "punct":
            c = m.group(g)
            if c == b"[":
                return ARR_OPEN
            if c == b"]":
                return ARR_CLOSE
            return _kw(c)
        if g == "dopen":
            return DICT_OPEN
        if g == "dclose":
            return DICT_CLOSE
        if g == "hex":
            return PStr(_hex_bytes(m.group(g)), True)
        b, self.p = _read_literal(self.d, self.p, self.end)
        return PStr(b, False)

    def parse(self, tok, allow_refs):
        """Parser.ParseObject."""
        if tok is ARR_OPEN:
            lst = []
            nxt = self.next
            while True:
                t = nxt()
                if t is None or t is ARR_CLOSE:
                    break
                tt = type(t)
                if tt is float or tt is PStr:
                    if tt is float and allow_refs:
                        lst.append(self.parse(t, True))
                    else:
                        lst.append(t)
                else:
                    lst.append(self.parse(t, allow_refs))
            return lst
        if tok is DICT_OPEN:
            d = {}
            while True:
                t = self.next()
                if t is None or t is DICT_CLOSE:
                    break
                if type(t) is not Name:
                    continue
                vt = self.next()
                if vt is None or vt is DICT_CLOSE:
                    d[str(t)] = NULL
                    break
                d[str(t)] = self.parse(vt, allow_refs)
            return d
        tt = type(tok)
        if tt is float:
            if allow_refs and tok >= 0 and tok == math.floor(tok):
                save = self.p
                t2 = self.next()
                if type(t2) is float and t2 >= 0 and t2 == math.floor(t2):
                    kw = self.next()
                    if type(kw) is Kw and kw == "R":
                        return Ref(int(tok), int(t2))
                self.p = save
            return tok
        if tt is Kw:
            if tok == "true":
                return True
            if tok == "false":
                return False
            if tok == "null":
                return NULL
        return tok


# ------------------------------------------------------------------------------------------ document
_SCAN_RE = re.compile(rb"(?<!d)stream(?=[\r\n]|\Z)|(?<![^\n\r ])[0-9]")


def inflate(raw):
    """PdfDoc.Inflate: optional zlib header skipped, raw deflate, partial output kept on corrupt data."""
    off = 0
    if len(raw) >= 2 and (raw[0] & 0x0F) == 8 and (((raw[0] << 8) | raw[1]) % 31) == 0:
        off = 2
    data = raw[off:]
    d = zlib.decompressobj(-15)
    try:
        out = d.decompress(data)
    except zlib.error:
        d = zlib.decompressobj(-15)
        parts = []
        for i in range(0, len(data), 512):
            try:
                parts.append(d.decompress(data[i:i + 512]))
            except zlib.error:
                break
        return b"".join(parts)
    try:
        out += d.flush()
    except zlib.error:
        pass
    return out


def png_unpredict(data, columns, colors, bpc):
    bpp = max(1, colors * bpc // 8)
    row_len = (columns * colors * bpc + 7) // 8
    out = bytearray()
    prev = bytearray(row_len)
    p = 0
    n = len(data)
    while p + 1 + row_len <= n:
        ft = data[p]
        p += 1
        row = bytearray(data[p:p + row_len])
        p += row_len
        for i in range(row_len):
            left = row[i - bpp] if i >= bpp else 0
            up = prev[i]
            ul = prev[i - bpp] if i >= bpp else 0
            if ft == 1:
                row[i] = (row[i] + left) & 0xFF
            elif ft == 2:
                row[i] = (row[i] + up) & 0xFF
            elif ft == 3:
                row[i] = (row[i] + ((left + up) >> 1)) & 0xFF
            elif ft == 4:
                pa = abs(up - ul)
                pb = abs(left - ul)
                pc = abs(left + up - 2 * ul)
                row[i] = (row[i] + (left if (pa <= pb and pa <= pc) else (up if pb <= pc else ul))) & 0xFF
        out += row
        prev = row
    return bytes(out)


def decode_text_string(s):
    """PdfDoc.DecodeTextString."""
    if s is None:
        return ""
    b = s.b
    if len(b) >= 2 and b[0] == 0xFE and b[1] == 0xFF:
        return b[2:].decode("utf-16-be", "replace")
    if len(b) >= 3 and b[0] == 0xEF and b[1] == 0xBB and b[2] == 0xBF:
        return b[3:].decode("utf-8", "replace")
    return b.decode("latin-1")


class PageInfo:
    __slots__ = ("index", "objnum", "dict", "resources", "media_box")

    def __init__(self, index, objnum, d, resources, media_box):
        self.index = index
        self.objnum = objnum
        self.dict = d
        self.resources = resources
        self.media_box = media_box


class PdfDoc:
    def __init__(self, data):
        self.data = data
        self.top = {}
        self.in_stm = {}
        self.cache = {}
        self.stm_data = {}
        self.decoded = {}
        self.objstm_count = 0
        self.compressed_count = 0
        self.trailer = None
        self.catalog = None
        self.pages = []
        self.warnings = []
        self._scan_top_level()
        self._load_objstms()
        self._find_trailer_and_catalog()
        if self.catalog is not None and "Pages" in self.catalog:
            self._walk_pages(self.catalog["Pages"], None, None, set(), 0)

    # -- object location (ScanTopLevel / LoadObjStms / FindTrailerAndCatalog)
    def _scan_top_level(self):
        d = self.data
        n = len(d)
        top = self.top
        search = _SCAN_RE.search
        i = 0
        while i < n:
            m = search(d, i)
            if m is None:
                break
            i = m.start()
            if d[i] == 0x73:
                e = d.find(b"endstream", i + 6)
                if e < 0:
                    break
                i = e + 9
                continue
            p = i
            num = 0
            while p < n and 48 <= d[p] <= 57 and num < 100000000:
                num = num * 10 + (d[p] - 48)
                p += 1
            s1 = p
            while p < n and d[p] in (32, 13, 10, 9):
                p += 1
            if p > s1 and p < n and 48 <= d[p] <= 57:
                while p < n and 48 <= d[p] <= 57:
                    p += 1
                s2 = p
                while p < n and d[p] in (32, 13, 10, 9):
                    p += 1
                if (p > s2 and p + 3 <= n and d[p:p + 3] == b"obj"
                        and (p + 3 == n or d[p + 3] in _WS_BYTES or d[p + 3] in _DELIM_BYTES)):
                    top[num] = i
                    i = p + 3
                    continue
            i = max(i + 1, s1)

    def _load_objstms(self):
        data = self.data
        for num in list(self.top):
            off = self.top[num]
            lim = min(len(data) - off, 400)
            head = data[off:off + lim]
            si = head.find(b"stream")
            if si >= 0:
                head = head[:si]
            if b"/ObjStm" not in head:
                continue
            st = self.get_object(num)
            if type(st) is not Stream:
                continue
            t = self.get(st.dict, "Type")
            if type(t) is not Name or t != "ObjStm":
                continue
            try:
                dec = self.decode_stream(st)
            except Exception as ex:  # mirrors the C# catch-all
                self.warnings.append("ObjStm %d: %s" % (num, ex))
                continue
            self.objstm_count += 1
            self.stm_data[num] = dec
            cnt = _to_int(self.get(st.dict, "N"))
            first = _to_int(self.get(st.dict, "First"))
            lx = Lexer(dec, 0, min(first, len(dec)))
            for _ in range(cnt):
                a = lx.next()
                b = lx.next()
                if type(a) is not float or type(b) is not float:
                    break
                on = int(a)
                oo = int(b)
                if on not in self.top and on not in self.in_stm:
                    self.in_stm[on] = (num, first + oo)
                    self.compressed_count += 1

    def _find_trailer_and_catalog(self):
        data = self.data
        pos = len(data)
        while self.catalog is None:
            frm = pos - 1
            t = data.rfind(b"trailer", 0, max(0, min(frm, len(data) - 7) + 7)) if frm >= 0 else -1
            if t < 0:
                break
            lx = Lexer(data, t + 7, len(data))
            d = lx.parse(lx.next(), True)
            if type(d) is dict and "Root" in d:
                if self.trailer is None:
                    self.trailer = d
                root = self.get(d, "Root")
                self.catalog = root if type(root) is dict else None
            pos = t
        if self.catalog is None:
            for num in list(self.top):
                o = self.get_object(num)
                d = o.dict if type(o) is Stream else (o if type(o) is dict else None)
                if d is None:
                    continue
                typ = self.get(d, "Type")
                if type(typ) is not Name:
                    continue
                if typ == "XRef" and "Root" in d:
                    self.trailer = d
                    root = self.get(d, "Root")
                    self.catalog = root if type(root) is dict else None
                    break
                if typ == "Catalog":
                    self.catalog = d
                    break
        if self.catalog is None:
            self.warnings.append("Catalog not found")

    def _walk_pages(self, node_ref, inh_res, inh_mb, seen, depth):
        if depth > 64:
            return
        r = node_ref if type(node_ref) is Ref else None
        if r is not None:
            if r.num in seen:
                return
            seen.add(r.num)
        node = self.resolve(node_ref)
        if type(node) is not dict:
            return
        typ = self.get(node, "Type")
        if type(typ) is not Name:
            typ = None
        res = self.get(node, "Resources")
        if type(res) is not dict:
            res = inh_res
        mb = self.to_rect(self.get(node, "MediaBox"))
        if mb is None:
            mb = inh_mb
        kids = self.get(node, "Kids")
        if type(kids) is not list:
            kids = None
        if (typ is not None and typ == "Pages") or (typ is None and kids is not None):
            if kids is not None:
                for k in kids:
                    self._walk_pages(k, res, mb, seen, depth + 1)
        else:
            self.pages.append(PageInfo(len(self.pages), r.num if r is not None else -1, node, res,
                                       mb if mb is not None else [0.0, 0.0, 612.0, 792.0]))

    def to_rect(self, o):
        if type(o) is not list or len(o) < 4:
            return None
        return [_num(self.resolve(o[i])) for i in range(4)]

    # -- object access
    def get_object(self, num):
        cache = self.cache
        if num in cache:
            return cache[num]
        cache[num] = NULL
        try:
            o = self._load_object(num)
        except Exception as ex:  # mirrors the C# catch-all
            self.warnings.append("obj %d: %s" % (num, ex))
            o = NULL
        cache[num] = o
        return o

    def _load_object(self, num):
        data = self.data
        off = self.top.get(num)
        if off is not None:
            lx = Lexer(data, off, len(data))
            lx.next()
            lx.next()
            lx.next()
            obj = lx.parse(lx.next(), True)
            if type(obj) is dict:
                save = lx.p
                kw = lx.next()
                if type(kw) is Kw and kw == "stream":
                    p = lx.p
                    n = len(data)
                    if p < n and data[p] == 13:
                        p += 1
                    if p < n and data[p] == 10:
                        p += 1
                    ln = -1
                    lo = self.get(obj, "Length")
                    if type(lo) is float:
                        ln = int(lo)
                    if not (ln >= 0 and p + ln <= n and self._is_endstream_at(p + ln)):
                        e = data.find(b"endstream", p)
                        if e < 0:
                            e = n
                        ln = e - p
                        while ln > 0 and data[p + ln - 1] in (10, 13):
                            ln -= 1
                    return Stream(obj, data[p:p + ln], num)
                lx.p = save
            return obj
        loc = self.in_stm.get(num)
        if loc is not None:
            dec = self.stm_data[loc[0]]
            lx = Lexer(dec, loc[1], len(dec))
            return lx.parse(lx.next(), True)
        return NULL

    def _is_endstream_at(self, p):
        data = self.data
        n = len(data)
        while p < n and data[p] in _WS_BYTES:
            p += 1
        return p + 9 <= n and data.startswith(b"endstream", p)

    def resolve(self, o):
        guard = 0
        while type(o) is Ref and guard < 32:
            guard += 1
            o = self.get_object(o.num)
        return o

    def get(self, d, key):
        if d is None:
            return None
        v = d.get(key, _MISSING)
        if v is _MISSING:
            return None
        if type(v) is Ref:
            v = self.resolve(v)
        return None if v is NULL else v

    # -- streams
    def decode_stream(self, st):
        if st.objnum > 0:
            c = self.decoded.get(st.objnum)
            if c is not None:
                return c
        data = st.raw
        f = self.get(st.dict, "Filter")
        parms = self.get(st.dict, "DecodeParms")
        filters = []
        parm_list = []
        if type(f) is Name:
            filters.append(str(f))
            parm_list.append(parms)
        elif type(f) is list:
            pl = parms if type(parms) is list else None
            for i, item in enumerate(f):
                nm = self.resolve(item)
                if type(nm) is Name:
                    filters.append(str(nm))
                    parm_list.append(self.resolve(pl[i]) if pl is not None and i < len(pl) else None)
        for i, fn in enumerate(filters):
            if fn == "FlateDecode" or fn == "Fl":
                data = inflate(data)
                dp = parm_list[i]
                if type(dp) is dict:
                    pred = _to_int(self.get(dp, "Predictor"))
                    if pred >= 10:
                        cols = _to_int(self.get(dp, "Columns")) if "Columns" in dp else 1
                        colors = _to_int(self.get(dp, "Colors")) if "Colors" in dp else 1
                        bpc = _to_int(self.get(dp, "BitsPerComponent")) if "BitsPerComponent" in dp else 8
                        data = png_unpredict(data, cols, colors, bpc)
            elif fn == "ASCIIHexDecode" or fn == "AHx":
                end = data.find(b">")
                h = _NONHEX_RE.sub(b"", data if end < 0 else data[:end])
                if len(h) % 2:
                    h += b"0"
                data = bytes.fromhex(h.decode("ascii"))
            else:
                break
        if st.objnum > 0:
            self.decoded[st.objnum] = data
        return data

    def get_page_content(self, p):
        c = self.get(p.dict, "Contents")
        parts = []
        if type(c) is Stream:
            parts.append(self.decode_stream(c))
        if type(c) is list:
            for e in c:
                s2 = self.resolve(e)
                if type(s2) is Stream:
                    parts.append(self.decode_stream(s2))
                    parts.append(b"\n")
        return b"".join(parts)

    # -- outline (bookmarks)
    def get_outline(self):
        res = []
        outlines = self.get(self.catalog, "Outlines")
        if type(outlines) is not dict:
            return res
        page_idx = {}
        for p in self.pages:
            if p.objnum > 0:
                page_idx[p.objnum] = p.index
        if "First" in outlines:
            self._walk_outline(outlines["First"], 1, page_idx, res, set())
        return res

    def _walk_outline(self, item_ref, level, page_idx, res, seen):
        cur = item_ref
        guard = 0
        while cur is not None and guard < 200000 and level < 50:
            guard += 1
            if type(cur) is Ref:
                if cur.num in seen:
                    break
                seen.add(cur.num)
            item = self.resolve(cur)
            if type(item) is not dict:
                break
            t = self.get(item, "Title")
            title = decode_text_string(t if type(t) is PStr else None)
            page = self._dest_page(item, page_idx)
            res.append((str(level), title, str(page)))
            if "First" in item:
                self._walk_outline(item["First"], level + 1, page_idx, res, seen)
            cur = item.get("Next")

    def _dest_page(self, item, page_idx):
        dest = self.get(item, "Dest")
        if dest is None:
            a = self.get(item, "A")
            if type(a) is dict:
                dest = self.get(a, "D")
        if type(dest) is PStr or type(dest) is Name:
            dest = self._lookup_named_dest(dest)
        if type(dest) is dict:
            dest = self.get(dest, "D")
        if type(dest) is list and len(dest) > 0:
            first = dest[0]
            if type(first) is Ref and first.num in page_idx:
                return page_idx[first.num] + 1
            if type(first) is float:
                return int(first) + 1
        return 0

    def _lookup_named_dest(self, name):
        key = str(name) if type(name) is Name else name.b.decode("latin-1")
        dests = self.get(self.catalog, "Dests")
        if type(dests) is dict and key in dests:
            return self.resolve(dests[key])
        names = self.get(self.catalog, "Names")
        tree = self.get(names, "Dests") if type(names) is dict else None
        return self._search_name_tree(tree, key, 0) if type(tree) is dict else None

    def _search_name_tree(self, node, key, depth):
        if node is None or depth > 32:
            return None
        nm = self.get(node, "Names")
        if type(nm) is list:
            for i in range(0, len(nm) - 1, 2):
                s = self.resolve(nm[i])
                if type(s) is PStr and s.b.decode("latin-1") == key:
                    return self.resolve(nm[i + 1])
        kids = self.get(node, "Kids")
        if type(kids) is list:
            for k in kids:
                kd = self.resolve(k)
                r = self._search_name_tree(kd if type(kd) is dict else None, key, depth + 1)
                if r is not None:
                    return r
        return None


_MISSING = object()


# ------------------------------------------------------------------------------------------ fonts
def _build_winansi():
    t = []
    for i in range(256):
        try:
            t.append(bytes((i,)).decode("cp1252"))
        except UnicodeDecodeError:
            t.append(chr(i))  # .NET maps the 5 undefined cp1252 bytes to the C1 controls
    t[0xA0] = " "
    t[0xAD] = "-"
    return t


_WINANSI = _build_winansi()

# Adobe Symbol encoding 0x20..0xFF ('\0' = undefined); Word maps Symbol-font glyphs to U+F020..U+F0FF.
_SYMBOL_ENC = (
    " !\u2200#\u2203%&\u220B()\u2217+,\u2212./0123456789:;<=>?"
    "\u2245\u0391\u0392\u03A7\u0394\u0395\u03A6\u0393\u0397\u0399\u03D1\u039A\u039B\u039C\u039D\u039F"
    "\u03A0\u0398\u03A1\u03A3\u03A4\u03A5\u03C2\u03A9\u039E\u03A8\u0396[\u2234]\u22A5_"
    "\u203E\u03B1\u03B2\u03C7\u03B4\u03B5\u03C6\u03B3\u03B7\u03B9\u03D5\u03BA\u03BB\u03BC\u03BD\u03BF"
    "\u03C0\u03B8\u03C1\u03C3\u03C4\u03C5\u03D6\u03C9\u03BE\u03C8\u03B6{|}\u223C\x00"
    + "\x00" * 32 +
    "\u20AC\u03D2\u2032\u2264\u2044\u221E\u0192\u2663\u2666\u2665\u2660\u2194\u2190\u2191\u2192\u2193"
    "\u00B0\u00B1\u2033\u2265\u00D7\u221D\u2202\u2022\u00F7\u2260\u2261\u2248\u2026\u23D0\u23AF\u21B5"
    "\u2135\u2111\u211C\u2118\u2297\u2295\u2205\u2229\u222A\u2283\u2287\u2284\u2282\u2286\u2208\u2209"
    "\u2220\u2207\u00AE\u00A9\u2122\u220F\u221A\u22C5\u00AC\u2227\u2228\u21D4\u21D0\u21D1\u21D2\u21D3"
    "\u25CA\u2329\u00AE\u00A9\u2122\u2211\u239B\u239C\u239D\u23A1\u23A2\u23A3\u23A7\u23A8\u23A9\u23AA"
    "\x00\u232A\u222B\u2320\u23AE\u2321\u239E\u239F\u23A0\u23A4\u23A5\u23A6\u23AB\u23AC\u23AD\x00"
)
_WINGDINGS = {0x6C: "\u25CF", 0x6E: "\u25A0", 0x71: "\u2751", 0x75: "\u25C6", 0x76: "\u2756",
              0xA7: "\u25AA", 0xA8: "\u25FB", 0xD8: "\u27A2", 0xE8: "\u2794", 0xF0: "\u21E8",
              0xFB: "\u2717", 0xFC: "\u2713", 0xFE: "\u2611"}
_FIX_NEEDED = re.compile("[\x00-\x1f\xa0\xad\uf000-\uf0ff]")


def map_symbol_pua(c, pua_kind):
    b = ord(c) - 0xF000
    if pua_kind == 1 and b >= 0x20 and b - 0x20 < len(_SYMBOL_ENC) and _SYMBOL_ENC[b - 0x20] != "\x00":
        return _SYMBOL_ENC[b - 0x20]
    if pua_kind == 2:
        w = _WINGDINGS.get(b)
        if w is not None:
            return w
    if b == 0x20:
        return " "
    if pua_kind == 0 and 0x20 < b < 0x7F:
        return chr(b)
    return "\u2022"


def fix_chars(u, pua_kind):
    if not u or _FIX_NEEDED.search(u) is None:
        return u
    out = []
    for c in u:
        if c == "\xa0":
            out.append(" ")
        elif c == "\xad":
            out.append("-")
        elif c == "\t":
            out.append(" ")
        elif c < " ":
            pass
        elif "\uf000" <= c <= "\uf0ff":
            out.append(map_symbol_pua(c, pua_kind))
        else:
            out.append(c)
    return "".join(out)


def _utf16be(b):
    return b.decode("utf-16-be", "replace")


def _bytes_to_int(b):
    v = 0
    for x in b:
        v = ((v << 8) | x) & 0xFFFFFFFF
    return v - 0x100000000 if v & 0x80000000 else v


def _dst_string(o):
    if type(o) is not PStr:
        return None
    if len(o.b) == 1:
        return chr(o.b[0])
    return _utf16be(o.b)


def parse_cmap(data):
    """TextExtractor.ParseCMap: bfchar/bfrange of a /ToUnicode CMap."""
    cmap = {}
    lx = Lexer(data, 0, len(data))
    ops = []
    while True:
        t = lx.next()
        if t is None:
            break
        if type(t) is not Kw:
            ops.append(lx.parse(t, False))
            continue
        if t == "endbfchar":
            for i in range(0, len(ops) - 1, 2):
                src = ops[i]
                if type(src) is not PStr:
                    continue
                dst = _dst_string(ops[i + 1])
                if dst is not None:
                    cmap[_bytes_to_int(src.b)] = dst
        elif t == "endbfrange":
            for i in range(0, len(ops) - 2, 3):
                lo = ops[i]
                hi = ops[i + 1]
                if type(lo) is not PStr or type(hi) is not PStr:
                    continue
                a = _bytes_to_int(lo.b)
                b = _bytes_to_int(hi.b)
                if b < a or b - a > 65535:
                    continue
                arr = ops[i + 2]
                if type(arr) is list:
                    c = a
                    while c <= b and c - a < len(arr):
                        dd = _dst_string(arr[c - a])
                        if dd is not None:
                            cmap[c] = dd
                        c += 1
                else:
                    ds = arr
                    if type(ds) is not PStr or len(ds.b) == 0:
                        continue
                    for c in range(a, b + 1):
                        nb = bytearray(ds.b)
                        add = c - a
                        k = len(nb) - 1
                        while add > 0 and k >= 0:
                            v = nb[k] + add
                            nb[k] = v & 0xFF
                            add = v >> 8
                            k -= 1
                        cmap[c] = chr(nb[0]) if len(nb) == 1 else _utf16be(bytes(nb))
        ops.clear()
    return cmap


class PdfFont:
    __slots__ = ("base_font", "subtype", "two_byte", "pua_kind", "to_uni", "first_char", "widths",
                 "missing_width", "cid_w", "dw", "_wcache", "_fcache")

    def __init__(self):
        self.base_font = ""
        self.subtype = ""
        self.two_byte = False
        self.pua_kind = 0
        self.to_uni = None
        self.first_char = 0
        self.widths = None
        self.missing_width = 0.0
        self.cid_w = None
        self.dw = 1000.0
        self._wcache = {}
        self._fcache = {}

    def decode(self, code):
        if self.to_uni is not None:
            s = self.to_uni.get(code)
            if s is not None:
                return s
        if self.two_byte:
            return "\uFFFD"
        return _WINANSI[code & 0xFF]

    def decode_fixed(self, code):
        s = self._fcache.get(code)
        if s is None:
            s = self._fcache[code] = fix_chars(self.decode(code), self.pua_kind)
        return s

    def width(self, code):
        w = self._wcache.get(code)
        if w is not None:
            return w
        if self.two_byte:
            cw = self.cid_w.get(code) if self.cid_w is not None else None
            w = cw / 1000.0 if cw is not None else self.dw / 1000.0
        else:
            i = code - self.first_char
            if self.widths is not None and 0 <= i < len(self.widths):
                w = self.widths[i] / 1000.0
            else:
                w = self.missing_width / 1000.0
        self._wcache[code] = w
        return w


def load_font(doc, d):
    f = PdfFont()
    if type(d) is not dict:
        return f
    st = doc.get(d, "Subtype")
    f.subtype = str(st) if type(st) is Name else ""
    bf = doc.get(d, "BaseFont")
    f.base_font = str(bf) if type(bf) is Name else ""
    low = f.base_font.lower()
    if "symbol" in low:
        f.pua_kind = 1
    elif "wingdings" in low:
        f.pua_kind = 2
    tu = doc.get(d, "ToUnicode")
    if type(tu) is Stream:
        f.to_uni = parse_cmap(doc.decode_stream(tu))
    if f.subtype == "Type0":
        f.two_byte = True
        dfs = doc.get(d, "DescendantFonts")
        if type(dfs) is list and len(dfs) > 0:
            cid = doc.resolve(dfs[0])
            if type(cid) is dict:
                dw = doc.get(cid, "DW")
                if type(dw) is float:
                    f.dw = dw
                w = doc.get(cid, "W")
                if type(w) is list:
                    f.cid_w = _parse_w(doc, w)
    else:
        fc = doc.get(d, "FirstChar")
        if type(fc) is float:
            f.first_char = int(fc)
        ws = doc.get(d, "Widths")
        if type(ws) is list:
            f.widths = [_num(doc.resolve(x)) for x in ws]
        desc = doc.get(d, "FontDescriptor")
        if type(desc) is dict:
            mw = doc.get(desc, "MissingWidth")
            if type(mw) is float:
                f.missing_width = mw
    return f


def _parse_w(doc, w):
    m = {}
    i = 0
    n = len(w)
    while i < n:
        a = doc.resolve(w[i])
        if type(a) is not float:
            i += 1
            continue
        c1 = int(a)
        if i + 1 >= n:
            break
        b = doc.resolve(w[i + 1])
        if type(b) is list:
            for k in range(len(b)):
                m[c1 + k] = _num(doc.resolve(b[k]))
            i += 2
        elif type(b) is float and i + 2 < n:
            c2 = int(b)
            wv = _num(doc.resolve(w[i + 2]))
            c = c1
            while c <= c2 and c - c1 < 70000:
                m[c] = wv
                c += 1
            i += 3
        else:
            break
    return m


# ------------------------------------------------------------------------------------------ text lines
class Seg:
    __slots__ = ("t", "fs", "b", "sep")

    def __init__(self, t, fs, b, sep):
        self.t = t
        self.fs = fs
        self.b = b
        self.sep = sep


class TextLine:
    __slots__ = ("segs", "x0", "y0", "x1", "y1", "fs", "artifact", "_text", "_nosup", "superscript_runs")

    def __init__(self, x0, y0, fs, artifact):
        self.segs = []
        self.x0 = x0
        self.y0 = y0
        self.x1 = 0.0
        self.y1 = 0.0
        self.fs = fs
        self.artifact = artifact
        self._text = None
        self._nosup = None
        self.superscript_runs = 0

    def ends_with_space(self):
        return bool(self.segs) and self.segs[-1].t.endswith(" ")

    def trailing_space_to_tab(self):
        s = self.segs[-1]
        s.t = s.t[:-1] + "\t"
        self._text = None

    def _build(self):
        # Superscripts (footnote markers) are short raised runs in a smaller font that touch normal text.
        segs = self.segs
        dom = 0.0
        for s in segs:
            if not s.sep and s.fs > dom and s.t.strip(NET_WS):
                dom = s.fs
        base_b = 0.0
        for s in segs:
            if not s.sep and s.t.strip(NET_WS) and s.fs >= 0.95 * dom:
                base_b = s.b
                break
        n = len(segs)
        lim_fs = 0.8 * dom
        lim_b = 0.25 * dom
        sup = [(not s.sep) and s.fs < lim_fs and s.b - base_b > lim_b and bool(s.t.strip(NET_WS)) for s in segs]
        a = []
        bb = []
        runs = 0
        k = 0
        while k < n:
            if not sup[k]:
                t = segs[k].t
                a.append(t)
                bb.append(t)
                k += 1
                continue
            e = k
            ln = 0
            while e < n and sup[e]:
                ln += utf16_len(segs[e].t)
                e += 1
            touch_left = k > 0 and not segs[k - 1].sep and bool(segs[k - 1].t.strip(NET_WS))
            touch_right = e < n and not segs[e].sep and bool(segs[e].t.strip(NET_WS))
            for i in range(k, e):
                a.append(segs[i].t)
            if ln <= 4 and (touch_left or touch_right):
                runs += 1
            else:
                for i in range(k, e):
                    bb.append(segs[i].t)
            k = e
        self.superscript_runs = runs
        self._text = "".join(a)
        self._nosup = "".join(bb)

    @property
    def text(self):
        if self._text is None:
            self._build()
        return self._text

    @property
    def text_nosup(self):
        if self._text is None:
            self._build()
        return self._nosup


class PageResult:
    def __init__(self, page):
        self.page = page
        self.width = 0.0
        self.height = 0.0
        self.lines = []
        self.warnings = []
        self.glyph_count = 0
        self.form_xobjects = 0
        self.superscript_runs = 0
        self.invisible_glyphs = 0
        self.white_glyphs = 0
        self.rotated_glyphs = 0
        self.text = ""
        self.text_nosup = ""


class GState:
    __slots__ = ("ctm", "font", "tfs", "tc", "tw", "th", "tl", "trise", "tr", "fill_white")

    def __init__(self):
        self.ctm = [1.0, 0.0, 0.0, 1.0, 0.0, 0.0]
        self.font = None
        self.tfs = 0.0
        self.tc = 0.0
        self.tw = 0.0
        self.th = 1.0
        self.tl = 0.0
        self.trise = 0.0
        self.tr = 0
        self.fill_white = False

    def clone(self):
        g = GState.__new__(GState)
        g.ctm = list(self.ctm)
        g.font = self.font
        g.tfs = self.tfs
        g.tc = self.tc
        g.tw = self.tw
        g.th = self.th
        g.tl = self.tl
        g.trise = self.trise
        g.tr = self.tr
        g.fill_white = self.fill_white
        return g


class McFrame:
    __slots__ = ("tag", "artifact_type", "actual_text", "actual_emitted")

    def __init__(self, tag=""):
        self.tag = tag
        self.artifact_type = ""
        self.actual_text = None
        self.actual_emitted = False


def _identity():
    return [1.0, 0.0, 0.0, 1.0, 0.0, 0.0]


def _mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def _mat(a, s):
    return [_num(a[s + i]) for i in range(6)]


_EI_RE = re.compile(rb"(?<=[\x00\t\n\x0c\r ])EI(?=[\x00\t\n\x0c\r ]|\Z)")


class TextExtractor:
    SPACE_GAP = 0.15
    TAB_GAP = 1.0
    LINE_SHIFT = 0.5
    BACK_JUMP = 1.0

    def __init__(self, doc):
        self.doc = doc
        self.fonts = {}
        self.page = None
        self.cur = None
        self.gs = GState()
        self.gstack = []
        self.tm = _identity()
        self.tlm = _identity()
        self.have_prev = False
        self.last_ws = True
        self.px1 = self.py1 = self.pfs = self.pdx = self.pdy = 0.0
        self.mc = []
        self.active_forms = set()
        self._ops = {
            "q": self._op_q, "Q": self._op_Q, "cm": self._op_cm, "BT": self._op_BT, "Tr": self._op_Tr,
            "g": self._op_g, "rg": self._op_rg, "k": self._op_k, "cs": self._op_cs, "sc": self._op_sc,
            "scn": self._op_sc, "Tf": self._op_Tf, "Tc": self._op_Tc, "Tw": self._op_Tw, "Tz": self._op_Tz,
            "TL": self._op_TL, "Ts": self._op_Ts, "Td": self._op_Td, "TD": self._op_TD, "Tm": self._op_Tm,
            "T*": self._op_Tstar, "Tj": self._op_Tj, "'": self._op_quote, "\"": self._op_dquote,
            "TJ": self._op_TJ, "Do": self._op_Do, "BMC": self._op_BMC, "BDC": self._op_BDC,
            "EMC": self._op_EMC, "BI": self._op_BI,
        }

    def extract_page(self, index):
        pi = self.doc.pages[index]
        page = PageResult(index + 1)
        mb = pi.media_box
        page.width = mb[2] - mb[0]
        page.height = mb[3] - mb[1]
        self.page = page
        self.cur = None
        self.have_prev = False
        self.last_ws = True
        self.gs = GState()
        self.gstack = []
        self.tm = _identity()
        self.tlm = _identity()
        self.mc = []
        self.active_forms = set()
        try:
            content = self.doc.get_page_content(pi)
            self.run_content(content, pi.resources, 0)
        except Exception as ex:  # mirrors the C# catch-all
            page.warnings.append("page: %s" % ex)
        main = []
        nosup = []
        for line in page.lines:
            t = line.text.strip(NET_WS)
            if not t:
                continue
            main.append(t)
            nosup.append(line.text_nosup.strip(NET_WS))
            page.superscript_runs += line.superscript_runs
        page.text = "\n".join(main)
        page.text_nosup = "\n".join(nosup)
        return page

    def run_content(self, data, res, depth):
        lx = Lexer(data, 0, len(data))
        nxt = lx.next
        parse = lx.parse
        ops = []
        table = self._ops
        while True:
            t = nxt()
            if t is None:
                break
            tt = type(t)
            if tt is float or tt is PStr or tt is Name:
                ops.append(t)
                continue
            if tt is not Kw or t == "true" or t == "false" or t == "null":
                ops.append(parse(t, False))
                continue
            fn = table.get(t)
            if fn is not None:
                try:
                    fn(ops, res, depth, lx)
                except Exception as ex:  # mirrors the C# per-operator catch
                    self.page.warnings.append("%s: %s" % (t, ex))
            ops.clear()

    def _td(self, tx, ty):
        self.tlm = _mul([1.0, 0.0, 0.0, 1.0, tx, ty], self.tlm)
        self.tm = list(self.tlm)

    # -- operators
    def _op_q(self, a, res, depth, lx):
        self.gstack.append(self.gs.clone())

    def _op_Q(self, a, res, depth, lx):
        if self.gstack:
            self.gs = self.gstack.pop()

    def _op_cm(self, a, res, depth, lx):
        if len(a) >= 6:
            self.gs.ctm = _mul(_mat(a, len(a) - 6), self.gs.ctm)

    def _op_BT(self, a, res, depth, lx):
        self.tm = _identity()
        self.tlm = _identity()

    def _op_Tr(self, a, res, depth, lx):
        if len(a) >= 1:
            self.gs.tr = int(_num(a[-1]))

    def _op_g(self, a, res, depth, lx):
        if len(a) >= 1:
            self.gs.fill_white = _num(a[-1]) >= 0.99

    def _op_rg(self, a, res, depth, lx):
        if len(a) >= 3:
            self.gs.fill_white = _num(a[-3]) >= 0.99 and _num(a[-2]) >= 0.99 and _num(a[-1]) >= 0.99

    def _op_k(self, a, res, depth, lx):
        if len(a) >= 4:
            self.gs.fill_white = (_num(a[-4]) <= 0.01 and _num(a[-3]) <= 0.01 and _num(a[-2]) <= 0.01
                                  and _num(a[-1]) <= 0.01)

    def _op_cs(self, a, res, depth, lx):
        self.gs.fill_white = False

    def _op_sc(self, a, res, depth, lx):
        if len(a) == 1:
            self.gs.fill_white = _num(a[0]) >= 0.99
        elif len(a) == 3:
            self.gs.fill_white = _num(a[0]) >= 0.99 and _num(a[1]) >= 0.99 and _num(a[2]) >= 0.99
        else:
            self.gs.fill_white = False

    def _op_Tf(self, a, res, depth, lx):
        if len(a) >= 2:
            nm = a[-2]
            self.gs.font = self._get_font(res, nm if type(nm) is Name else None)
            self.gs.tfs = _num(a[-1])

    def _op_Tc(self, a, res, depth, lx):
        if len(a) >= 1:
            self.gs.tc = _num(a[-1])

    def _op_Tw(self, a, res, depth, lx):
        if len(a) >= 1:
            self.gs.tw = _num(a[-1])

    def _op_Tz(self, a, res, depth, lx):
        if len(a) >= 1:
            self.gs.th = _num(a[-1]) / 100.0

    def _op_TL(self, a, res, depth, lx):
        if len(a) >= 1:
            self.gs.tl = _num(a[-1])

    def _op_Ts(self, a, res, depth, lx):
        if len(a) >= 1:
            self.gs.trise = _num(a[-1])

    def _op_Td(self, a, res, depth, lx):
        if len(a) >= 2:
            self._td(_num(a[-2]), _num(a[-1]))

    def _op_TD(self, a, res, depth, lx):
        if len(a) >= 2:
            self.gs.tl = -_num(a[-1])
            self._td(_num(a[-2]), _num(a[-1]))

    def _op_Tm(self, a, res, depth, lx):
        if len(a) >= 6:
            self.tlm = _mat(a, len(a) - 6)
            self.tm = list(self.tlm)

    def _op_Tstar(self, a, res, depth, lx):
        self._td(0.0, -self.gs.tl)

    def _op_Tj(self, a, res, depth, lx):
        if len(a) >= 1:
            s = a[-1]
            if type(s) is PStr:
                self.show(s)

    def _op_quote(self, a, res, depth, lx):
        self._td(0.0, -self.gs.tl)
        if len(a) >= 1:
            s = a[-1]
            if type(s) is PStr:
                self.show(s)

    def _op_dquote(self, a, res, depth, lx):
        if len(a) >= 3:
            self.gs.tw = _num(a[-3])
            self.gs.tc = _num(a[-2])
        self._td(0.0, -self.gs.tl)
        if len(a) >= 1:
            s = a[-1]
            if type(s) is PStr:
                self.show(s)

    def _op_TJ(self, a, res, depth, lx):
        if len(a) >= 1:
            arr = a[-1]
            if type(arr) is list:
                for e in arr:
                    te = type(e)
                    if te is PStr:
                        self.show(e)
                    elif te is float:
                        gs = self.gs
                        tx = -e / 1000.0 * gs.tfs * gs.th
                        tm = self.tm
                        tm[4] += tx * tm[0]
                        tm[5] += tx * tm[1]

    def _op_Do(self, a, res, depth, lx):
        if len(a) >= 1:
            nm = a[-1]
            self._do_xobject(res, nm if type(nm) is Name else None, depth)

    def _op_BMC(self, a, res, depth, lx):
        self.mc.append(McFrame(str(a[0]) if len(a) > 0 and type(a[0]) is Name else ""))

    def _op_BDC(self, a, res, depth, lx):
        doc = self.doc
        f = McFrame()
        if len(a) > 0 and type(a[0]) is Name:
            f.tag = str(a[0])
        props = None
        if len(a) > 1:
            props = a[1] if type(a[1]) is dict else None
            pn = a[1] if type(a[1]) is Name else None
            if props is None and pn is not None and res is not None:
                pr = doc.get(res, "Properties")
                if type(pr) is dict:
                    pv = doc.get(pr, str(pn))
                    props = pv if type(pv) is dict else None
        if props is not None:
            at = doc.get(props, "ActualText")
            if type(at) is PStr:
                f.actual_text = decode_text_string(at)
            if f.tag == "Artifact":
                st = doc.get(props, "Subtype")
                ty = doc.get(props, "Type")
                if type(st) is Name:
                    f.artifact_type = str(st)
                elif type(ty) is Name:
                    f.artifact_type = str(ty)
                else:
                    f.artifact_type = "Artifact"
        if f.tag == "Artifact" and len(f.artifact_type) == 0:
            f.artifact_type = "Artifact"
        self.mc.append(f)

    def _op_EMC(self, a, res, depth, lx):
        if self.mc:
            self.mc.pop()

    def _op_BI(self, a, res, depth, lx):
        while True:
            t = lx.next()
            if t is None:
                return
            if type(t) is Kw and t == "ID":
                break
        m = _EI_RE.search(lx.d, lx.p + 1, lx.end)
        lx.p = m.end() if m is not None else lx.end

    def _current_artifact(self):
        for f in reversed(self.mc):
            if f.tag == "Artifact":
                return f.artifact_type
        return ""

    def _actual_text_frame(self):
        for f in self.mc:
            if f.actual_text is not None:
                return f
        return None

    def _do_xobject(self, res, name, depth):
        doc = self.doc
        if name is None or res is None or depth > 8:
            return
        xo = doc.get(res, "XObject")
        if type(xo) is not dict:
            return
        if str(name) not in xo:
            return
        st = doc.resolve(xo[str(name)])
        if type(st) is not Stream:
            return
        sub = doc.get(st.dict, "Subtype")
        if type(sub) is not Name or sub != "Form":
            return
        if st.objnum in self.active_forms:
            return
        self.active_forms.add(st.objnum)
        fres = doc.get(st.dict, "Resources")
        if type(fres) is not dict:
            fres = res
        m = _identity()
        marr = doc.get(st.dict, "Matrix")
        if type(marr) is list and len(marr) >= 6:
            for i in range(6):
                m[i] = _num(doc.resolve(marr[i]))
        data = doc.decode_stream(st)
        save_stack = self.gstack
        save_gs = self.gs.clone()
        save_tm = self.tm
        save_tlm = self.tlm
        save_mc = len(self.mc)
        self.gstack = []
        self.gs.ctm = _mul(m, self.gs.ctm)
        self.page.form_xobjects += 1
        try:
            self.run_content(data, fres, depth + 1)
        finally:
            self.gstack = save_stack
            self.gs = save_gs
            self.tm = save_tm
            self.tlm = save_tlm
            del self.mc[save_mc:]
            self.active_forms.discard(st.objnum)

    def _get_font(self, res, name):
        if name is None or res is None:
            return None
        fd = self.doc.get(res, "Font")
        if type(fd) is not dict:
            return None
        key = str(name)
        if key not in fd:
            return None
        fo = fd[key]
        r = fo if type(fo) is Ref else None
        if r is not None:
            f = self.fonts.get(r.num)
            if f is not None:
                return f
        f = load_font(self.doc, self.doc.resolve(fo))
        if r is not None:
            self.fonts[r.num] = f
        return f

    # -- glyphs
    def show(self, s):
        gs = self.gs
        f = gs.font
        if f is None:
            return
        b = s.b
        n = len(b)
        i = 0
        atf = self._actual_text_frame()
        tm = self.tm
        c0, c1, c2, c3, c4, c5 = gs.ctm
        tfs = gs.tfs
        tc = gs.tc
        tw = gs.tw
        th = gs.th
        trise = gs.trise
        page = self.page
        two = f.two_byte
        emit = self.emit
        sqrt = math.sqrt
        while i < n:
            if two and i + 1 < n:
                code = (b[i] << 8) | b[i + 1]
                nb = 2
            else:
                code = b[i]
                nb = 1
            i += nb
            w0 = f.width(code)
            a0, a1, a2, a3, a4, a5 = tm
            m0 = a0 * c0 + a1 * c2
            m1 = a0 * c1 + a1 * c3
            m2 = a2 * c0 + a3 * c2
            m3 = a2 * c1 + a3 * c3
            m4 = a4 * c0 + a5 * c2 + c4
            m5 = a4 * c1 + a5 * c3 + c5
            sx = trise * m2 + m4
            sy = trise * m3 + m5
            tx = (w0 * tfs + tc + (tw if (nb == 1 and code == 32) else 0.0)) * th
            ex = sx + tx * m0
            ey = sy + tx * m1
            dlen = sqrt(m0 * m0 + m1 * m1)
            if dlen > 1e-9:
                dx = m0 / dlen
                dy = m1 / dlen
            else:
                dx = 1.0
                dy = 0.0
            fs = abs(tfs) * sqrt(m2 * m2 + m3 * m3)
            tm[4] += tx * tm[0]
            tm[5] += tx * tm[1]
            if atf is not None:
                u = "" if atf.actual_emitted else atf.actual_text
                atf.actual_emitted = True
                u = fix_chars(u, f.pua_kind)
            else:
                u = f.decode_fixed(code)
            if u.strip(NET_WS):
                if gs.tr == 3 or gs.tr == 7:
                    page.invisible_glyphs += 1
                elif gs.fill_white:
                    page.white_glyphs += 1
                if abs(dy) > 0.05 or dx < 0:
                    page.rotated_glyphs += 1
            emit(u, sx, sy, ex, ey, fs, dx, dy)

    def _new_line(self, sx, sy, fs):
        cur = TextLine(sx, sy, fs, self._current_artifact())
        self.cur = cur
        self.page.lines.append(cur)
        self.last_ws = True
        return cur

    def emit(self, u, sx, sy, ex, ey, fs, dx, dy):
        if fs < 0.01:
            fs = 0.01
        ws = bool(u) and not u.strip(NET_WS)
        cur = self.cur
        if not self.have_prev or cur is None:
            cur = self._new_line(sx, sy, fs)
        else:
            pdx = self.pdx
            pdy = self.pdy
            pfs = self.pfs
            vx = sx - self.px1
            vy = sy - self.py1
            along = vx * pdx + vy * pdy
            perp = -vx * pdy + vy * pdx
            dot = dx * pdx + dy * pdy
            mfs = fs if fs > pfs else pfs
            if dot < 0.95 or abs(perp) > self.LINE_SHIFT * mfs or along < -self.BACK_JUMP * mfs:
                cur = self._new_line(sx, sy, fs)
            elif along > self.SPACE_GAP * (fs if fs < pfs else pfs) and not ws and len(u) > 0:
                tab = along > self.TAB_GAP * mfs
                if not self.last_ws:
                    cur.segs.append(Seg("\t" if tab else " ", fs, 0.0, True))
                    cur._text = None
                    self.last_ws = True
                elif tab and cur.ends_with_space():
                    cur.trailing_space_to_tab()
        if u:
            cur.segs.append(Seg(u, fs, -sx * dy + sy * dx, False))
            cur._text = None
            self.last_ws = ws
        cur.x1 = ex
        cur.y1 = ey
        self.have_prev = True
        self.px1 = ex
        self.py1 = ey
        self.pfs = fs
        self.pdx = dx
        self.pdy = dy
        self.page.glyph_count += 1


# ------------------------------------------------------------------------------------------ page level (PowerShell part)
_LABEL_RX = (
    re.compile(r"(?:^|" + _S + r")(?:Page" + _S + r"+)?((?:[A-Z]{1,2}|\d{1,2})-\d{1,3})" + _S + r"*$"),
    re.compile(r"^(?:Page" + _S + r"+)?((?:[A-Z]{1,2}|\d{1,2})-\d{1,3})(?:" + _S + r"|$)"),
    re.compile(r"(?:^|" + _S + r")([ivxlc]{1,7})" + _S + r"*$"),
)
_WS_RUN = re.compile(_S + "+")


def printed_label(footer_lines):
    """Get-SpecPrintedLabel: footer label such as "12-6", "13-28", "E-4", "iii" (bottom-up footer lines)."""
    for fl in footer_lines:
        t = net_trim(_WS_RUN.sub(" ", fl))
        for rx in _LABEL_RX:
            m = rx.search(t)
            if m:
                return m.group(1)
    return ""


class PageSummary:
    __slots__ = ("page", "text", "text_nosup", "label", "footer_label_text", "header", "footer", "glyphs",
                 "form_xobjects", "superscript_runs", "invisible", "white", "rotated", "warnings")


def summarize_page(r):
    s = PageSummary()
    s.page = r.page
    s.text = r.text
    s.text_nosup = r.text_nosup
    header = []
    footer = []
    footer_by_y = []
    head_lim = r.height - HEADER_BAND_PT
    for line in r.lines:
        t = line.text.strip(NET_WS)
        if not t:
            continue
        art = line.artifact
        art_l = art.lower()
        if art_l == "header" or (art == "" and line.y0 >= head_lim):
            header.append(t)
        elif art_l == "footer" or (art == "" and line.y0 <= FOOTER_BAND_PT):
            footer.append(t)
            footer_by_y.append((line.y0, t))
    bottom_up = [t for _, t in sorted(footer_by_y, key=lambda x: x[0])]
    s.label = printed_label(bottom_up)
    s.footer_label_text = bottom_up[0] if bottom_up else ""
    s.header = header
    s.footer = footer
    s.glyphs = r.glyph_count
    s.form_xobjects = r.form_xobjects
    s.superscript_runs = r.superscript_runs
    s.invisible = r.invisible_glyphs
    s.white = r.white_glyphs
    s.rotated = r.rotated_glyphs
    s.warnings = list(r.warnings)
    return s


class Extraction:
    """Result of extracting the whole document (or a page subset)."""

    def __init__(self, pdf_bytes, pages=None, progress=False):
        t0 = time.perf_counter()
        self.sha256 = hashlib.sha256(pdf_bytes).hexdigest().upper()
        self.doc = PdfDoc(pdf_bytes)
        self.parse_seconds = time.perf_counter() - t0
        ex = TextExtractor(self.doc)
        self.page_count = len(self.doc.pages)
        wanted = range(1, self.page_count + 1) if pages is None else [p for p in pages if 1 <= p <= self.page_count]
        self.pages = {}
        for n, p in enumerate(wanted, 1):
            self.pages[p] = summarize_page(ex.extract_page(p - 1))
            if progress and n % 100 == 0:
                print("  %d pages, %.1fs" % (n, time.perf_counter() - t0), flush=True)
        self.outline = self.doc.get_outline()
        self.extract_seconds = time.perf_counter() - t0 - self.parse_seconds

    def labels(self):
        return {p: s.label for p, s in self.pages.items()}

    def pages_file(self, nosup=False):
        parts = []
        for p in sorted(self.pages):
            s = self.pages[p]
            parts.append("--- PAGE %d ---\n" % p)
            t = s.text_nosup if nosup else s.text
            if t:
                parts.append(t)
                parts.append("\n")
        return "".join(parts)

    def outline_tsv(self):
        labels = self.labels()
        out = ["level\ttitle\tpdfPage\tprintedLabel\n"]
        for level, title, pg in self.outline:
            pgi = int(pg)
            title = net_trim(re.sub(r"[\t\r\n]+", " ", title))
            out.append("%s\t%s\t%d\t%s\n" % (level, title, pgi, labels.get(pgi, "")))
        return "".join(out)

    def labels_json(self):
        labels = self.labels()
        doc = {"source_sha256": self.sha256, "page_count": self.page_count,
               "labels": {str(p): labels[p] for p in sorted(labels)}}
        return json.dumps(doc, indent=1).replace("\n", "\r\n")

    def pagemeta(self):
        pages = []
        for p in sorted(self.pages):
            s = self.pages[p]
            pages.append({"pdfPage": p, "label": s.label, "footerLabelText": s.footer_label_text,
                          "chars": utf16_len(s.text), "lines": len(s.text.split("\n")), "glyphs": s.glyphs,
                          "formXObjects": s.form_xobjects, "superscriptRuns": s.superscript_runs,
                          "invisibleGlyphs": s.invisible, "whiteFillGlyphs": s.white,
                          "rotatedGlyphs": s.rotated, "headerLines": s.header, "footerLines": s.footer,
                          "warnings": s.warnings})
        return {"source": SPEC_PDF.name, "sourceSha256": self.sha256, "pageCount": self.page_count,
                "topLevelObjects": len(self.doc.top), "objectStreams": self.doc.objstm_count,
                "compressedObjects": self.doc.compressed_count,
                "hasPageLabels": self.doc.catalog is not None and "PageLabels" in self.doc.catalog,
                "outlineEntries": len(self.outline), "docWarnings": self.doc.warnings, "pages": pages}


# ------------------------------------------------------------------------------------------ quote check (Test-SpecQuote)
_CMP_TRANSLATE = {}
for _c in "\u2018\u2019\u201A\u201B\u2032\u00B4\u0060":
    _CMP_TRANSLATE[ord(_c)] = "'"
for _c in "\u201C\u201D\u201E\u201F\u2033":
    _CMP_TRANSLATE[ord(_c)] = '"'
for _c in "\u2010\u2011\u2012\u2013\u2014\u2015\u2212\u00AD":
    _CMP_TRANSLATE[ord(_c)] = "-"
for _c in "\u00A0\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200A\u202F\u205F\u3000\t":
    _CMP_TRANSLATE[ord(_c)] = " "
for _c in "\u200B\u200C\u200D\uFEFF":
    _CMP_TRANSLATE[ord(_c)] = None
del _c
_RX_DROP = re.compile(r"-[ ]*\r?\n[ ]*")
_RX_JOIN = re.compile("(?<=" + _NS + r")-[ ]*\r?\n[ ]*(?=" + _NS + ")")
_PAGE_MARK = re.compile(r"(?m)^--- PAGE (\d+) ---\r?\n")


def _lower1(c):
    lc = c.lower()
    return lc[0] if lc else c


def _drop_line_end_hyphen(t):
    # -replace '(?<=\p{L})-[ ]*\r?\n[ ]*(?=\p{Ll})' runs case-insensitively in PowerShell: .NET lowercases the
    # input character before testing the class, so the lookahead also accepts upper-case letters.
    def repl(m):
        s, e = m.start(), m.end()
        if s > 0 and e < len(t):
            before = unicodedata.category(_lower1(t[s - 1]))
            after = unicodedata.category(_lower1(t[e]))
            if before[0] == "L" and after == "Ll":
                return ""
        return m.group(0)
    return _RX_DROP.sub(repl, t)


def comparable(text, drop=False):
    """ConvertTo-SpecComparable."""
    if not text:
        return ""
    t = unicodedata.normalize("NFKC", text).translate(_CMP_TRANSLATE)
    if drop:
        t = _drop_line_end_hyphen(t)
    t = _RX_JOIN.sub("-", t)
    t = _WS_RUN.sub(" ", t)
    return t.strip(NET_WS)


def _u16_index(s, i):
    return i if s.isascii() else utf16_len(s[:i])


def _find_normalized(text, quote, prefix=""):
    """Find-SpecNormalized (case-sensitive): (index, prefixLen) or None."""
    qa = comparable(quote)
    qb = comparable(quote, True)
    for drop in (False, True):
        p = comparable(text, drop)
        for q in (qa, qb):
            i = p.find(q)
            if i >= 0:
                return _u16_index(p, i), utf16_len(comparable(prefix, drop))
    ps = comparable(text).replace(" ", "")
    qs = qa.replace(" ", "")
    i = ps.find(qs)
    if i >= 0:
        return _u16_index(ps, i), utf16_len(comparable(prefix).replace(" ", ""))
    return None


def _remove_furniture(text, meta):
    if meta is None:
        return text
    lines = re.split(r"\r?\n", text)
    for f in list(meta[0]) + list(meta[1]):
        if not f:
            continue
        try:
            lines.remove(f)
        except ValueError:
            pass
    return "\n".join(lines)


def split_pages(raw):
    """Get-SpecPages: page number -> text between its marker and the next one."""
    pages = {}
    ms = list(_PAGE_MARK.finditer(raw))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(raw)
        pages[int(m.group(1))] = raw[m.end():end]
    return pages


def quote_found(quote, page, variants, meta):
    """Test-SpecQuote(...).Found: case-sensitive hit on the page (main, then nosup) or starting on it and
    continuing on the next page (running header/footer removed)."""
    if len(comparable(quote)) == 0:
        return False
    for pages in variants:
        if page not in pages:
            return False
        hit = _find_normalized(pages[page], quote)
        if hit is None and (page + 1) in pages:
            body_a = _remove_furniture(pages[page], meta.get(page)).rstrip(NET_WS)
            body_b = _remove_furniture(pages[page + 1], meta.get(page + 1))
            hit = _find_normalized(body_a + "\n" + body_b, quote, body_a)
            if hit is not None and hit[0] >= hit[1]:
                hit = None
        if hit is not None:
            return True
    return False


# ------------------------------------------------------------------------------------------ element index (build-spec-index.ps1)
_RX_ELEMENT = re.compile(r"^Number:" + _S + r"*(\d+)" + _S + r"+Name:" + _S + r"*(.*?)" + _S + r"*$")
_RX_ELEMENT_STOP = re.compile(r"^(Character Type|Representation|Purpose|Maximum Length)", re.I)
_RX_C13 = re.compile(r"^13\.2" + _S, re.I)
_RX_C14 = re.compile(r"^14\." + _S, re.I)


def _ps_range(a, b):
    return range(a, b + 1) if b >= a else range(a, b - 1, -1)


def elements_tsv(pages_raw, nosup_raw, outline_tsv_text, labels, meta):
    pages = split_pages(pages_raw)
    pages_nosup = split_pages(nosup_raw)
    outline = []
    for line in outline_tsv_text.split("\n")[1:]:
        f = line.split("\t")
        if len(f) < 3 or line == "":
            continue
        outline.append((int(f[0]), f[1], int(f[2])))
    c13 = next(o for o in outline if _RX_C13.search(o[1]))
    c14 = next(o for o in outline if _RX_C14.search(o[1]))
    elements = []
    for p in _ps_range(c13[2], c14[2] - 1):
        lines = pages.get(p, "").split("\n")
        for i in range(len(lines)):
            m = _RX_ELEMENT.search(lines[i])
            if not m:
                continue
            name = m.group(2)
            k = i + 1
            while (k < len(lines) and k <= i + 2 and not _RX_ELEMENT_STOP.search(lines[k])
                   and utf16_len(net_trim(lines[k])) < 40):
                sep = "" if (lines[k].startswith("/") or name.endswith("-")) else " "
                name = name + sep + net_trim(lines[k])
                k += 1
            name = net_trim(_WS_RUN.sub(" ", name))
            anchor = "Number: %s Name: %s" % (m.group(1), name)
            found = quote_found(anchor, p, (pages, pages_nosup), meta)
            elements.append((int(m.group(1)), name, p, labels.get(p, ""), found))
    out = ["number\tname\tpdfPage\tprintedLabel\tanchorVerified\n"]
    for num, name, p, label, found in sorted(elements, key=lambda e: (e[0], e[2])):
        out.append("%d\t%s\t%d\t%s\t%s\n" % (num, name, p, label, "True" if found else "False"))
    return "".join(out)


# ------------------------------------------------------------------------------------------ build / parity / check
def _sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest().upper()


def _write_text(path, text, newline_ok=True):
    Path(path).write_bytes(text.encode("utf-8"))


def build(out_dir, pdf_path=SPEC_PDF, progress=True):
    """Extract the PDF and write pages, nosup, outline, elements, page labels (+ diagnostic pagemeta)."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    data = Path(pdf_path).read_bytes()
    ext = Extraction(data, progress=progress)
    pages_raw = ext.pages_file(False)
    nosup_raw = ext.pages_file(True)
    outline = ext.outline_tsv()
    meta = {p: (s.header, s.footer) for p, s in ext.pages.items()}
    elements = elements_tsv(pages_raw, nosup_raw, outline, ext.labels(), meta)
    _write_text(out_dir / PAGES_NAME, pages_raw)
    _write_text(out_dir / NOSUP_NAME, nosup_raw)
    _write_text(out_dir / OUTLINE_NAME, outline)
    _write_text(out_dir / ELEMENTS_NAME, elements)
    _write_text(out_dir / LABELS_NAME, ext.labels_json())
    seconds = time.perf_counter() - t0
    pm = ext.pagemeta()
    pm["generator"] = GENERATOR
    pm["generatorVersion"] = GENERATOR_VERSION
    pm["pythonVersion"] = platform.python_version()
    pm["parseSeconds"] = round(ext.parse_seconds, 2)
    pm["extractSeconds"] = round(ext.extract_seconds, 2)
    pm["buildSeconds"] = round(seconds, 2)
    _write_text(out_dir / PAGEMETA_NAME, json.dumps(pm, ensure_ascii=False, indent=1) + "\n")
    warnings = len(ext.doc.warnings) + sum(len(s.warnings) for s in ext.pages.values())
    return {"pages": ext.page_count, "glyphs": sum(s.glyphs for s in ext.pages.values()),
            "outline_entries": len(ext.outline), "elements": elements.count("\n") - 1,
            "warnings": warnings, "seconds": round(seconds, 2)}


def _read_text(path):
    return Path(path).read_bytes().decode("utf-8")


def _labels_from_pagemeta(path):
    j = json.loads(Path(path).read_bytes().decode("utf-8-sig"))
    return {int(p["pdfPage"]): (p.get("label") or "") for p in j["pages"]}


def _labels_from_json(path):
    j = json.loads(Path(path).read_bytes().decode("utf-8-sig"))
    return {int(k): v for k, v in j["labels"].items()}


def _line_diff(a, b):
    """(number of differing lines, first differing 1-based line, short cause)."""
    la = a.split("\n")
    lb = b.split("\n")
    sm = difflib.SequenceMatcher(None, la, lb, autojunk=False)
    count = 0
    first = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            count += max(i2 - i1, j2 - j1)
            if not first:
                first = i1 + 1
    if re.sub(r"[ \t\n]", "", a) == re.sub(r"[ \t\n]", "", b):
        cause = "whitespace/tab placement" if len(la) == len(lb) else "line split/merge (same characters)"
    elif len(la) != len(lb):
        cause = "line count and characters differ"
    else:
        cause = "characters differ"
    return count, first, cause


def compare(out_dir, base_dir=BASELINE_DIR, verbose=True):
    """Compare a build in out_dir with the baseline; returns a result dict."""
    out_dir = Path(out_dir)
    res = {"diffs": []}
    for key, name in (("pages", PAGES_NAME), ("nosup", NOSUP_NAME)):
        base = split_pages(_read_text(Path(base_dir) / name))
        port = split_pages(_read_text(out_dir / name))
        total = sorted(set(base) | set(port))
        same = 0
        for p in total:
            a = base.get(p)
            b = port.get(p)
            if a == b:
                same += 1
                continue
            count, first, cause = _line_diff(a or "", b or "")
            res["diffs"].append({"file": name, "page": p, "lines": count, "first_line": first, "cause": cause})
            if verbose:
                print("  %s page %d: %d line(s) differ (first at line %d)" % (key, p, count, first))
        res[key + "_identical"] = same
        res[key + "_total"] = len(total)
        res[key + "_file_identical"] = _sha256_file(Path(base_dir) / name) == _sha256_file(out_dir / name)
    for key, name in (("outline", OUTLINE_NAME), ("elements", ELEMENTS_NAME)):
        a = _read_text(Path(base_dir) / name)
        b = _read_text(out_dir / name)
        res[key + "_identical"] = a == b
        res[key + "_rows"] = b.count("\n") - 1
        if a != b:
            count, first, cause = _line_diff(a, b)
            res["diffs"].append({"file": name, "page": 0, "lines": count, "first_line": first, "cause": cause})
            if verbose:
                print("  %s: %d row(s) differ (first at line %d)" % (name, count, first))
    port_labels = _labels_from_json(out_dir / LABELS_NAME)
    base_labels = _labels_from_pagemeta(Path(base_dir) / PAGEMETA_NAME)
    bad = sorted(p for p in set(base_labels) | set(port_labels) if base_labels.get(p) != port_labels.get(p))
    res["labels_identical"] = not bad
    res["labels_same_pages"] = len(set(base_labels) | set(port_labels)) - len(bad)
    for p in bad:
        res["diffs"].append({"file": LABELS_NAME, "page": p, "lines": 1, "first_line": 0, "cause": "printed label differs"})
        if verbose:
            print("  label page %d differs" % p)
    active_labels = SPEC_TEXT_DIR / LABELS_NAME
    res["labels_file_identical_to_active"] = (active_labels.exists()
                                              and _sha256_file(active_labels) == _sha256_file(out_dir / LABELS_NAME))
    res["all_identical"] = (res["pages_identical"] == res["pages_total"] and res["nosup_identical"] == res["nosup_total"]
                            and res["pages_file_identical"] and res["nosup_file_identical"]
                            and res["outline_identical"] and res["elements_identical"] and res["labels_identical"])
    return res


def _report_md(res, out_dir, origin, build_seconds):
    ok = lambda b: "identical" if b else "DIFFERENT"
    lines = [
        "# ATL105 2026-5 text extraction - Python port parity report",
        "",
        "Generated %s by `%s` %s (Python %s) from `%s`." % (
            datetime.now(timezone.utc).isoformat(timespec="seconds"), GENERATOR, GENERATOR_VERSION,
            platform.python_version(), SPEC_PDF.name),
        "Compared with `baseline-powershell/` (extract-pdf-text.ps1 + build-spec-index.ps1, PowerShell 5.1 + C#).",
        "",
        "| Output | Compared | Result |",
        "|---|---|---|",
        "| %s | %d/%d pages identical, file bytes %s | %s |" % (
            PAGES_NAME, res["pages_identical"], res["pages_total"], ok(res["pages_file_identical"]),
            ok(res["pages_identical"] == res["pages_total"] and res["pages_file_identical"])),
        "| %s | %d/%d pages identical, file bytes %s | %s |" % (
            NOSUP_NAME, res["nosup_identical"], res["nosup_total"], ok(res["nosup_file_identical"]),
            ok(res["nosup_identical"] == res["nosup_total"] and res["nosup_file_identical"])),
        "| %s | %d rows | %s |" % (OUTLINE_NAME, res["outline_rows"], ok(res["outline_identical"])),
        "| %s | %d rows | %s |" % (ELEMENTS_NAME, res["elements_rows"], ok(res["elements_identical"])),
        "| printed page labels (%s vs pagemeta) | %d/%d pages | %s |" % (
            LABELS_NAME, res["labels_same_pages"], res["pages_total"], ok(res["labels_identical"])),
        "",
        "Active text origin: **%s**. Python build time: %s s." % (
            origin, "n/a" if build_seconds is None else "%.1f" % build_seconds),
        "",
        "## Remaining differences",
        "",
    ]
    if not res["diffs"]:
        lines.append("None - every output is byte-for-byte identical to the baseline.")
    else:
        lines.append("| File | PDF page | Lines differing | First differing line | Cause |")
        lines.append("|---|---|---|---|---|")
        for d in res["diffs"]:
            lines.append("| %s | %s | %d | %d | %s |" % (d["file"], d["page"] or "-", d["lines"], d["first_line"], d["cause"]))
    return "\n".join(lines) + "\n"


def write_manifest(res, origin, report_rel="python-port/" + REPORT_NAME):
    pdf_sha = hashlib.sha256(SPEC_PDF.read_bytes()).hexdigest().upper()
    outputs = {}
    for name in ACTIVE_FILES:
        path = SPEC_TEXT_DIR / name
        if path.exists():
            outputs[name] = _sha256_file(path)
    manifest = {
        "pdf_file": SPEC_PDF.name,
        "pdf_sha256": pdf_sha,
        "page_count": res.get("pages_total", 0),
        "generator": GENERATOR,
        "generator_version": GENERATOR_VERSION,
        "python_version": platform.python_version(),
        "active_text_origin": origin,
        "outputs": outputs,
        "parity": {
            "pages_identical": res.get("pages_identical", 0),
            "pages_total": res.get("pages_total", 0),
            "nosup_identical": res.get("nosup_identical", 0),
            "outline_identical": bool(res.get("outline_identical")),
            "elements_identical": bool(res.get("elements_identical")),
            "labels_identical": bool(res.get("labels_identical")),
            "report": report_rel,
        },
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    _write_text(MANIFEST_FILE, json.dumps(manifest, indent=1) + "\n")
    return manifest


def parity(out_dir, promote=False):
    out_dir = Path(out_dir)
    if not all((out_dir / n).exists() for n in ACTIVE_FILES):
        print("outputs missing in %s - building first" % out_dir)
        print(json.dumps(build(out_dir)))
    res = compare(out_dir)
    previous = None
    if MANIFEST_FILE.exists():
        try:
            previous = json.loads(MANIFEST_FILE.read_text(encoding="utf-8")).get("active_text_origin")
        except (ValueError, OSError):
            previous = None
    if res["all_identical"] and promote:
        for name in ACTIVE_FILES:
            shutil.copyfile(out_dir / name, SPEC_TEXT_DIR / name)
        origin = "python-port"
    else:
        same_as_active = all((SPEC_TEXT_DIR / n).exists() and _sha256_file(SPEC_TEXT_DIR / n) == _sha256_file(out_dir / n)
                             for n in ACTIVE_FILES)
        origin = "python-port" if (previous == "python-port" and same_as_active and res["all_identical"]) \
            else "baseline-powershell"
    build_seconds = None
    pm = out_dir / PAGEMETA_NAME
    if pm.exists():
        try:
            build_seconds = json.loads(pm.read_text(encoding="utf-8")).get("buildSeconds")
        except ValueError:
            build_seconds = None
    report_rel = REPORT_NAME
    try:
        report_rel = (out_dir / REPORT_NAME).resolve().relative_to(SPEC_TEXT_DIR.resolve()).as_posix()
    except ValueError:
        report_rel = str((out_dir / REPORT_NAME).resolve())
    _write_text(out_dir / REPORT_NAME, _report_md(res, out_dir, origin, build_seconds))
    write_manifest(res, origin, report_rel)
    print("pages %d/%d, nosup %d/%d, outline %s, elements %s, labels %s -> %s; active text origin: %s" % (
        res["pages_identical"], res["pages_total"], res["nosup_identical"], res["nosup_total"],
        res["outline_identical"], res["elements_identical"], res["labels_identical"],
        "PARITY" if res["all_identical"] else "DIFFERENCES", origin))
    return 0 if res["all_identical"] else 1


def check():
    """Re-hash the active outputs (and the PDF) against source-manifest.json without writing anything."""
    if not MANIFEST_FILE.exists():
        print("source-manifest.json missing")
        return 1
    manifest = json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
    ok = True
    pdf_sha = hashlib.sha256(SPEC_PDF.read_bytes()).hexdigest().upper()
    good = pdf_sha == manifest.get("pdf_sha256") == SPEC_PDF_SHA256
    ok &= good
    print("%s %s" % ("OK " if good else "BAD", SPEC_PDF.name))
    for name, sha in sorted(manifest.get("outputs", {}).items()):
        path = SPEC_TEXT_DIR / name
        good = path.exists() and _sha256_file(path) == sha
        ok &= good
        print("%s %s" % ("OK " if good else "BAD", name))
    missing = [n for n in ACTIVE_FILES if n not in manifest.get("outputs", {})]
    for name in missing:
        print("BAD %s (not in manifest)" % name)
    ok &= not missing
    print("active text origin: %s; parity pages %s/%s" % (
        manifest.get("active_text_origin"), manifest.get("parity", {}).get("pages_identical"),
        manifest.get("parity", {}).get("pages_total")))
    return 0 if ok else 1


def _parse_pages_arg(s):
    pages = []
    for part in s.split(","):
        if "-" in part:
            a, b = part.split("-", 1)
            pages.extend(range(int(a), int(b) + 1))
        elif part.strip():
            pages.append(int(part))
    return pages


def diff_pages(pages, nosup=False, show=1):
    """Developer aid: extract pages in memory and compare with the baseline (prints at most 120 chars per line)."""
    data = SPEC_PDF.read_bytes()
    t0 = time.perf_counter()
    ext = Extraction(data, pages=pages)
    base = split_pages(_read_text(BASELINE_DIR / (NOSUP_NAME if nosup else PAGES_NAME)))
    bad = 0
    for p in pages:
        s = ext.pages.get(p)
        if s is None:
            continue
        mine = s.text_nosup if nosup else s.text
        theirs = base.get(p, "")
        theirs = theirs[:-1] if theirs.endswith("\n") else theirs
        if mine == theirs:
            continue
        bad += 1
        count, first, cause = _line_diff(theirs, mine)
        print("page %d: %d line(s) differ, first at %d (%s)" % (p, count, first, cause))
        la = theirs.split("\n")
        lb = mine.split("\n")
        shown = 0
        for i in range(max(len(la), len(lb))):
            x = la[i] if i < len(la) else None
            y = lb[i] if i < len(lb) else None
            if x != y:
                print("   L%d base: %r" % (i + 1, (x or "")[:120]))
                print("   L%d port: %r" % (i + 1, (y or "")[:120]))
                shown += 1
                if shown >= show:
                    break
    print("%d/%d pages differ (%.1fs)" % (bad, len(pages), time.perf_counter() - t0))
    return 1 if bad else 0


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="pdf_extract", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="extract the 2026-5 PDF into --out")
    b.add_argument("--out", default=str(PORT_DIR))
    b.add_argument("--pdf", default=str(SPEC_PDF))
    p = sub.add_parser("parity", help="compare --out with baseline-powershell; write parity-report.md and source-manifest.json")
    p.add_argument("--out", default=str(PORT_DIR))
    p.add_argument("--promote", action="store_true", help="on 100%% parity copy the outputs over the active text files")
    sub.add_parser("check", help="re-hash the active outputs against source-manifest.json (read-only)")
    d = sub.add_parser("diff", help="developer aid: compare selected pages with the baseline in memory")
    d.add_argument("--pages", required=True, help="e.g. 1-40,97,368")
    d.add_argument("--nosup", action="store_true")
    d.add_argument("--show", type=int, default=1)
    args = ap.parse_args(argv)
    if args.cmd == "build":
        info = build(args.out, args.pdf)
        print(json.dumps(info))
        return 0
    if args.cmd == "parity":
        return parity(args.out, args.promote)
    if args.cmd == "check":
        return check()
    if args.cmd == "diff":
        return diff_pages(_parse_pages_arg(args.pages), args.nosup, args.show)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
