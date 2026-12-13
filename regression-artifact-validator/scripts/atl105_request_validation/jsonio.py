"""Strict JSON loading (reuses delivery_gates.parse_json), hashing and RFC 6901 JSON pointers."""

import hashlib
import json
import sys
from pathlib import Path

from .paths import SCRIPTS_DIR

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import delivery_gates  # noqa: E402  (framework helper, imported unchanged)

parse_json = delivery_gates.parse_json
emv_tags = delivery_gates.emv_tags


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def load_json(path: Path):
    """Return (value, sha256, error). Strict: duplicate keys and NaN/Infinity are errors."""
    raw = path.read_bytes()
    digest = sha256_bytes(raw)
    try:
        return parse_json(raw.decode("utf-8-sig"), path.name), digest, None
    except (ValueError, UnicodeDecodeError) as exc:
        return None, digest, f"{type(exc).__name__}: {exc}"


def iter_jsonl(path: Path):
    """Yield (line_number, value, error) for each non-blank line, streaming."""
    with open(path, encoding="utf-8-sig") as stream:
        for number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                yield number, parse_json(line, f"{path.name}:{number}"), None
            except ValueError as exc:
                yield number, None, f"{type(exc).__name__}: {exc}"


def escape_token(token) -> str:
    return str(token).replace("~", "~0").replace("/", "~1")


def pointer(*parts) -> str:
    return "".join("/" + escape_token(p) for p in parts)


def resolve_pointer(document, ptr: str):
    if ptr == "":
        return document
    node = document
    for raw in ptr.split("/")[1:]:
        token = raw.replace("~1", "/").replace("~0", "~")
        if isinstance(node, list):
            node = node[int(token)]
        else:
            node = node[token]
    return node


def dumps_value(value) -> str:
    if isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, sort_keys=True)
