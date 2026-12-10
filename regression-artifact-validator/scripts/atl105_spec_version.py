"""The ATL105 Message Format Specifications release that new AI-team runs are validated against.

The release is set in one place: specifications/ATL105/docs/specs/atl105-spec-version.json. The run validator and the
knowledge base read it from there. The retired releases listed in that file are never used for a new run.
Run this file to print the active release and to check that its PDF and text are the pinned ones.
"""

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

SPECS_DIR = Path(__file__).resolve().parents[1] / "specifications" / "ATL105" / "docs" / "specs"
PIN_FILE = SPECS_DIR / "atl105-spec-version.json"
PIN = json.loads(PIN_FILE.read_text(encoding="utf-8"))

RELEASE = PIN["release"]
RELEASE_DATE = PIN["releaseDate"]
PDF_PATH = SPECS_DIR / PIN["pdf"]["file"]
PDF_PAGES = PIN["pdf"]["pages"]
TEXT_PATH = SPECS_DIR / PIN["text"]["file"]
RETIRED = dict(PIN["retiredReleases"])
FOOTER_RELEASE = re.compile(r"Specification Release Version:\s*(\S+)\s+[A-Z][a-z]+ \d{1,2}, \d{4}")


def release_of_text(path):
    """Release named by most page footers of a page-marked ATL105 text ('?' when it has none)."""
    found = Counter(FOOTER_RELEASE.findall(re.sub(r"\s+", " ", Path(path).read_text(encoding="utf-8", errors="replace"))))
    return found.most_common(1)[0][0] if found else "?"


def problems():
    """-> why the pinned PDF / text cannot be used (empty when both are present and are the pinned files)."""
    missing = [f"missing: {p}" for p in (PDF_PATH, TEXT_PATH) if not p.is_file()]
    if missing:
        return missing
    out = []
    if hashlib.sha256(PDF_PATH.read_bytes()).hexdigest() != PIN["pdf"]["sha256"]:
        out.append(f"{PDF_PATH.name} is not the pinned ATL105 {RELEASE} PDF (SHA-256 differs)")
    text = TEXT_PATH.read_bytes().replace(b"\r\n", b"\n")  # git checks text files out with CRLF on Windows
    if hashlib.sha256(text).hexdigest() != PIN["text"]["sha256LF"]:
        out.append(f"{TEXT_PATH.name} is not the pinned ATL105 {RELEASE} text (SHA-256 differs)")
    pages = len(re.findall(rb"(?m)^--- PAGE \d+ ---", text))
    if pages != PIN["text"]["pages"]:
        out.append(f"{TEXT_PATH.name}: {pages} pages, {PIN['text']['pages']} expected")
    if release_of_text(TEXT_PATH) != RELEASE:
        out.append(f"{TEXT_PATH.name}: the page footers name release {release_of_text(TEXT_PATH)}, not {RELEASE}")
    return out


def require_release(version, what="the ATL105 text"):
    """Stop when a validation is about to use another release than the pinned one."""
    if version != RELEASE:
        sys.exit(f"{what} is ATL105 release {version}, but new runs are validated against ATL105 {RELEASE} only "
                 f"(set in {PIN_FILE.name}). Retired releases: {', '.join(RETIRED)}.")


def main():
    print(f"ATL105 release for new-run validation: {RELEASE} ({RELEASE_DATE})")
    print(f"  PDF : {PDF_PATH}")
    print(f"  text: {TEXT_PATH}")
    print(f"  retired, never used for a new run: {', '.join(RETIRED)}")
    bad = problems()
    for p in bad:
        print(f"  PROBLEM: {p}")
    print("check: " + ("FAILED" if bad else "PASSED"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
