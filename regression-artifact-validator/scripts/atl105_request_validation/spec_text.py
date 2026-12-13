"""ATL105 2026-5 page text, page labels and the verbatim quote checker.

Match modes, strictest first:
  exact   - whitespace/typography-normalised quote is a substring of the cited page (case-sensitive)
  nosup   - the same against the variant with superscript runs (footnote markers) removed
  loose   - case-insensitive sequence of alphanumeric tokens; used for table cells that the
            extraction splits across columns. Loose matches are flagged in reports.
A quote may start on the cited page and continue on the next page ("spans_next_page").
"""

import argparse
import functools
import hashlib
import json
import re
import sys
import unicodedata

from .paths import SPEC_PDF, SPEC_PDF_SHA256, SPEC_TEXT_DIR

PAGES_FILE = SPEC_TEXT_DIR / "atl105_2026-5_pages.txt"
PAGES_NOSUP_FILE = SPEC_TEXT_DIR / "atl105_2026-5_pages_nosup.txt"
LABELS_FILE = SPEC_TEXT_DIR / "atl105_2026-5_page_labels.json"

_PAGE_SPLIT = re.compile(r"--- PAGE (\d+) ---\n")
_HEADER_LINES = (
    re.compile(r"^BUYPASS\S* Platform ATL105 Message Format Specifications\s*$"),
    re.compile(r"^Software Version:\s+ATL105\s*$"),
    re.compile(r"^Specification Release Version:\s+2026-5\s*$"),
    re.compile(r"^November 06, 2026\s*$"),
)
_TRANSLATE = {
    0x2018: "'", 0x2019: "'", 0x201A: "'", 0x201B: "'", 0x2032: "'",
    0x201C: '"', 0x201D: '"', 0x201E: '"', 0x2033: '"',
    0x2010: "-", 0x2011: "-", 0x2012: "-", 0x2013: "-", 0x2014: "-", 0x2212: "-",
    0x2022: " ", 0x25CF: " ", 0xF0B7: " ", 0xF0A7: " ", 0x00B7: " ",
    0x00A0: " ", 0x2007: " ", 0x202F: " ", 0x00AD: None, 0x200B: None, 0xFEFF: None,
}


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).translate(_TRANSLATE)
    text = re.sub(r"(?<=\w)-[ \t]*\n[ \t]*(?=\w)", "-", text)
    return re.sub(r"\s+", " ", text).strip()


def tokens(text: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", normalize(text).lower()))


def _split_pages(raw: str) -> dict:
    parts = _PAGE_SPLIT.split(raw)
    pages = {}
    for i in range(1, len(parts) - 1, 2):
        pages[int(parts[i])] = parts[i + 1].rstrip("\n")
    return pages


class SpecText:
    def __init__(self):
        self.pages = _split_pages(PAGES_FILE.read_text(encoding="utf-8-sig"))
        self.pages_nosup = _split_pages(PAGES_NOSUP_FILE.read_text(encoding="utf-8-sig"))
        meta = json.loads(LABELS_FILE.read_text(encoding="utf-8-sig"))
        self.labels = {int(k): v for k, v in meta["labels"].items()}
        self.page_count = len(self.pages)
        self.text_sha256 = hashlib.sha256(PAGES_FILE.read_bytes()).hexdigest().upper()
        self._norm = {}

    def label(self, page: int) -> str:
        return self.labels.get(page, "")

    def body(self, page: int, variant: str = "main") -> str:
        source = self.pages if variant == "main" else self.pages_nosup
        lines = source.get(page, "").split("\n")
        out, skipped_label = [], False
        for index, line in enumerate(lines):
            if index < 6 and any(p.match(line) for p in _HEADER_LINES):
                continue
            if index < 6 and not skipped_label and line.strip() == self.label(page) and line.strip():
                skipped_label = True
                continue
            out.append(line)
        return "\n".join(out)

    def _view(self, key):
        if key not in self._norm:
            kind, variant, first, last = key
            text = "\n".join(self.body(p, variant) for p in range(first, last + 1) if p in self.pages)
            self._norm[key] = normalize(text) if kind == "norm" else tokens(text)
        return self._norm[key]

    def verify(self, quote: str, page: int) -> dict:
        """Verify a quote on a PDF page. Returns found, match_mode, pages, printed labels."""
        result = {"quote": quote, "pdf_page": page, "printed_page": self.label(page), "found": False,
                  "match_mode": "none", "pages": [], "spans_next_page": False}
        if not isinstance(page, int) or page not in self.pages or not quote or not quote.strip():
            result["error"] = "invalid page or empty quote"
            return result
        nq, tq = normalize(quote), tokens(quote)
        if len(tq.split()) < 3:
            result["error"] = "quote too short to verify (fewer than 3 words)"
            return result
        spans = [(page, page)] + ([(page, page + 1)] if page + 1 in self.pages else [])
        for mode, kind, variant, needle in (("exact", "norm", "main", nq), ("nosup", "norm", "nosup", nq),
                                            ("loose", "tok", "main", tq), ("loose", "tok", "nosup", tq)):
            for first, last in spans:
                hay = self._view((kind, variant, first, last))
                hit = (f" {needle} " in f" {hay} ") if kind == "tok" else (needle in hay)
                if hit:
                    if last > first and self._found_on_single(kind, variant, needle, first):
                        last = first
                    result.update(found=True, match_mode=mode, pages=list(range(first, last + 1)),
                                  spans_next_page=last > first)
                    if last > first:
                        result["printed_page"] = f"{self.label(first)}..{self.label(last)}"
                    return result
        result["found_on_other_pages"] = self.locate(quote, limit=5)
        return result

    def _found_on_single(self, kind, variant, needle, page):
        hay = self._view((kind, variant, page, page))
        return (f" {needle} " in f" {hay} ") if kind == "tok" else (needle in hay)

    def locate(self, quote: str, limit: int = 20) -> list:
        nq, tq = normalize(quote), tokens(quote)
        hits = []
        for p in sorted(self.pages):
            if nq and nq in self._view(("norm", "main", p, p)):
                hits.append({"pdf_page": p, "printed_page": self.label(p), "match_mode": "exact"})
            elif tq and f" {tq} " in f" {self._view(('tok', 'main', p, p))} ":
                hits.append({"pdf_page": p, "printed_page": self.label(p), "match_mode": "loose"})
            if len(hits) >= limit:
                break
        return hits

    def grep(self, pattern: str, first: int = 1, last: int = 10 ** 6, limit: int = 60) -> list:
        rx = re.compile(pattern)
        out = []
        for p in sorted(self.pages):
            if first <= p <= last:
                for line in self.body(p).split("\n"):
                    if rx.search(line):
                        out.append((p, self.label(p), line))
                        if len(out) >= limit:
                            return out
        return out


@functools.lru_cache(maxsize=1)
def load() -> SpecText:
    return SpecText()


def pdf_sha256() -> str:
    return hashlib.sha256(SPEC_PDF.read_bytes()).hexdigest().upper()


def pdf_link(page: int) -> str:
    return SPEC_PDF.as_uri() + f"#page={page}"


def verify_rule_files(paths) -> list:
    spec = load()
    results = []
    for path in paths:
        data = json.loads(open(path, encoding="utf-8-sig").read())
        rules = data["rules"] if isinstance(data, dict) else data
        for rule in rules:
            for q in rule.get("quotes", []):
                r = spec.verify(q.get("text", ""), q.get("pdf_page"))
                r["rule_id"] = rule.get("rule_id")
                r["file"] = str(path)
                results.append(r)
    return results


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="spec_text", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verify", help="verify a verbatim quote on a PDF page")
    v.add_argument("--page", type=int, required=True)
    v.add_argument("--quote")
    v.add_argument("--quote-file", help="UTF-8 file holding the quote (avoids shell quoting problems)")
    lo = sub.add_parser("locate", help="find the PDF pages holding a quote")
    lo.add_argument("--quote")
    lo.add_argument("--quote-file")
    s = sub.add_parser("show", help="print PDF pages (table cells separated by ' | ')")
    s.add_argument("--page", type=int, required=True)
    s.add_argument("--to", type=int)
    g = sub.add_parser("grep", help="regex search over page bodies")
    g.add_argument("--pattern", required=True)
    g.add_argument("--first", type=int, default=1)
    g.add_argument("--last", type=int, default=10 ** 6)
    g.add_argument("--max", type=int, default=60)
    r = sub.add_parser("verify-rules", help="verify every quote in rule-book JSON files")
    r.add_argument("files", nargs="+")
    sub.add_parser("check-pdf", help="confirm the pinned PDF hash")
    args = ap.parse_args(argv)
    spec = load()

    def quote_arg():
        if args.quote_file:
            return open(args.quote_file, encoding="utf-8-sig").read().strip()
        return args.quote or ""

    if args.cmd == "verify":
        print(json.dumps(spec.verify(quote_arg(), args.page), ensure_ascii=False, indent=1))
    elif args.cmd == "locate":
        print(json.dumps(spec.locate(quote_arg()), ensure_ascii=False, indent=1))
    elif args.cmd == "show":
        for p in range(args.page, (args.to or args.page) + 1):
            print(f"########## PDF page {p} (printed {spec.label(p)})")
            print(spec.body(p).replace("\t", " | "))
    elif args.cmd == "grep":
        for p, label, line in spec.grep(args.pattern, args.first, args.last, args.max):
            print(f"p.{p} ({label}) | {line.replace(chr(9), ' | ')}")
    elif args.cmd == "verify-rules":
        results = verify_rule_files(args.files)
        bad = [x for x in results if not x["found"]]
        for x in results:
            mark = "OK " if x["found"] else "BAD"
            print(f"{mark} {x['rule_id']} p.{x['pdf_page']} [{x['match_mode']}] {x['quote'][:90]!r}"
                  + ("" if x["found"] else f" other_pages={x.get('found_on_other_pages')}"))
        print(f"{len(results) - len(bad)}/{len(results)} quotes verified")
        return 1 if bad else 0
    elif args.cmd == "check-pdf":
        actual = pdf_sha256()
        print(json.dumps({"pdf": str(SPEC_PDF), "sha256": actual, "pinned": SPEC_PDF_SHA256,
                          "match": actual == SPEC_PDF_SHA256}, indent=1))
        return 0 if actual == SPEC_PDF_SHA256 else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
