"""Normalised, read-only view of one BR delivery folder (BR, scenarios, test cases, test data).

Test cases are streamed: `iter_test_cases()` yields one TestCase at a time with its TD files loaded,
so a 110 MB test_cases.jsonl never has to sit in memory at once.
"""

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

from .jsonio import iter_jsonl, load_json, pointer, sha256_file
from .paths import DENYLIST, IN_SCOPE_FILES, IN_SCOPE_TEST_DATA_GLOB

# --- element value kinds (declared by the test case `method` of each request element) -------------
STAND_IN_METHODS = {
    "realistic_pan", "realistic_track2_discretionary", "realistic_expiry_date", "realistic_track1_data",
    "realistic_terminal_id", "realistic_terminal_capability", "realistic_emv_card_sequence",
    "spec_tlv_composite", "awaiting_client_value", "format_synthesis",
}
RUNTIME_METHODS = {"flow_response_runtime_value"}
CARRIED_METHODS = {"flow_carried_value"}
# Lengths computed from a sibling field (e.g. EMV Chip Data Length) must be correct in the JSON.
DERIVED_METHODS = {"derived_at_wire_encoding", "derived_from_linked_field"}
OMITTED_METHODS = {"omitted"}
NEGATIVE_METHOD_PREFIX = "deliberate_violation"

VALUE_KINDS = ("literal", "stand_in", "runtime_link", "carried", "derived", "negative_target",
               "omitted", "undeclared")
# Assigned by a check (never by a method) when runtime-linked values provably cancel out of a relation.
RUNTIME_CANCELLED = "runtime_cancelled"


def method_kind(method) -> str:
    method = method or ""
    if method.startswith(NEGATIVE_METHOD_PREFIX):
        return "negative_target"
    if method in STAND_IN_METHODS:
        return "stand_in"
    if method in RUNTIME_METHODS:
        return "runtime_link"
    if method in CARRIED_METHODS:
        return "carried"
    if method in DERIVED_METHODS:
        return "derived"
    if method in OMITTED_METHODS:
        return "omitted"
    if not method:
        return "undeclared"
    return "literal"


def td_key(name: str) -> str:
    """Spec element name -> test data JSON key ('Pump/Lane Number' -> 'PumpLaneNumber')."""
    return re.sub(r"[^A-Za-z0-9]", "", name or "")


_INDEXED = re.compile(r"^(?P<base>.*?)\s*\[(?P<n>\d+)\]$")


# --- test data ---------------------------------------------------------------------------------------
@dataclass
class TDFile:
    rel: str
    path: Path
    sha256: str = ""
    data: object = None
    error: str = None

    @property
    def message_name(self):
        if isinstance(self.data, dict) and len(self.data) == 1:
            return next(iter(self.data))
        return None

    @property
    def message(self):
        name = self.message_name
        return self.data[name] if name is not None and isinstance(self.data[name], dict) else None

    def header(self) -> dict:
        msg = self.message or {}
        return {k: v for k, v in msg.items() if not isinstance(v, (dict, list))}

    def segments(self) -> list:
        """[(segment_key, segment_dict)] in file order."""
        msg = self.message or {}
        return [(k, v) for k, v in msg.items() if isinstance(v, dict)]

    def segment_types(self) -> list:
        return [str(v.get("SegmentType")) for _, v in self.segments()]

    def segment(self, seg_type: str):
        for key, value in self.segments():
            if str(value.get("SegmentType")) == str(seg_type):
                return key, value
        return None, None

    def ptr(self, *parts) -> str:
        return pointer(self.message_name or "", *parts)


def load_td(root: Path, rel: str) -> TDFile:
    path = root.joinpath(*rel.replace("\\", "/").split("/"))
    td = TDFile(rel=rel, path=path)
    if not path.is_file():
        td.error = "file not found"
        return td
    td.data, td.sha256, td.error = load_json(path)
    if td.error is None and (not isinstance(td.data, dict) or len(td.data) != 1
                             or not isinstance(next(iter(td.data.values())), dict)):
        td.error = "test data file must hold exactly one message object"
    return td


# --- test cases ----------------------------------------------------------------------------------------
@dataclass
class Step:
    tc: "TestCase"
    index: int
    leg: dict
    request: dict
    raw: dict
    td: TDFile
    tc_base: str

    @property
    def role(self):
        return (self.raw or {}).get("role") or self.leg.get("role")

    @property
    def txn_code(self):
        return self.leg.get("code")

    @property
    def entry_code(self):
        return self.leg.get("entry_code")

    @property
    def leg_message(self):
        return self.leg.get("message")

    def tc_ptr(self, *parts) -> str:
        return self.tc_base + pointer(*parts)

    def element(self, segment_key: str, td_field: str, item_index: int = None, sub_field: str = None):
        """Return (element_name, entry) of the test case request element behind a TD field."""
        seg = (self.request or {}).get(segment_key) or {}
        wanted = sub_field if sub_field is not None else td_field
        suffix = "" if not item_index else f" [{item_index + 1}]"
        for name, entry in seg.items():
            match = _INDEXED.match(name)
            base, n = (match.group("base"), int(match.group("n"))) if match else (name, 1)
            if td_key(base) == wanted and ((item_index or 0) + 1) == n:
                return name, entry
        for name, entry in seg.items():
            if td_key(name) == td_key(wanted + suffix):
                return name, entry
        return None, None

    def value_kind(self, segment_key: str, td_field: str, item_index: int = None, sub_field: str = None) -> str:
        _, entry = self.element(segment_key, td_field, item_index, sub_field)
        if entry is None and sub_field is not None:
            _, entry = self.element(segment_key, td_field, item_index)
        return method_kind((entry or {}).get("method")) if entry is not None else "undeclared"

    def negative_target_segments(self) -> set:
        out = set()
        for seg_name, elements in (self.request or {}).items():
            for _, entry in (elements or {}).items():
                if str((entry or {}).get("method", "")).startswith(NEGATIVE_METHOD_PREFIX + "_missing_segment"):
                    out.add(seg_name)
        return out

    def negative_target_elements(self) -> set:
        out = set()
        for seg_name, elements in (self.request or {}).items():
            for name, entry in (elements or {}).items():
                if str((entry or {}).get("method", "")).startswith(NEGATIVE_METHOD_PREFIX):
                    out.add((seg_name, td_key(_INDEXED.sub(r"\g<base>", name))))
        return out


@dataclass
class TestCase:
    raw: dict
    line_no: int
    steps: list = field(default_factory=list)

    id = property(lambda self: self.raw.get("id"))
    display_id = property(lambda self: self.raw.get("display_id"))
    name = property(lambda self: self.raw.get("name"))
    polarity = property(lambda self: self.raw.get("polarity"))
    negative_class = property(lambda self: self.raw.get("negative_class"))
    test_type = property(lambda self: self.raw.get("test_type"))
    scenario_id = property(lambda self: self.raw.get("scenario_id"))
    dimensions = property(lambda self: self.raw.get("dimensions") or {})

    @property
    def is_negative(self) -> bool:
        return str(self.polarity).lower() == "negative"

    @property
    def td_refs(self) -> list:
        legs = self.raw.get("test_data_leg_files")
        if legs:
            return list(legs)
        return [self.raw["test_data_file"]] if self.raw.get("test_data_file") else []


def build_steps(tc: TestCase, root: Path, td_cache: dict = None):
    raw = tc.raw
    legs = {leg.get("step"): leg for leg in (raw.get("tx_legs") or []) if isinstance(leg, dict)}
    refs = tc.td_refs
    steps = []
    if raw.get("steps"):
        for i, st in enumerate(raw["steps"]):
            number = st.get("step") or (i + 1)
            rel = refs[i] if i < len(refs) else None
            td = (td_cache or {}).get(rel) or (load_td(root, rel) if rel else None)
            steps.append(Step(tc, number, legs.get(number) or {}, st.get("request") or {}, st, td,
                              pointer("steps", i)))
    else:
        rel = refs[0] if refs else None
        td = (td_cache or {}).get(rel) or (load_td(root, rel) if rel else None)
        steps.append(Step(tc, 1, legs.get(1) or (raw.get("tx_legs") or [{}])[0] or {},
                          raw.get("request") or {}, None, td, ""))
    tc.steps = steps
    return tc


# --- delivery (one BR folder) ----------------------------------------------------------------------
class Delivery:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.folder = self.root.name
        self.inventory = []
        self.errors = []
        self.br_doc = self._load("business_requirements")
        self.scenarios_doc = self._load("business_scenarios")
        self.supporting_rules_doc = self._load("scenario_supporting_rules")
        self.follow_on_rows = self._load_csv("follow_on_leg_combinations")
        self.td_rel = sorted("test_data/" + p.name for p in self.root.glob(IN_SCOPE_TEST_DATA_GLOB))
        tc_path = self.root / IN_SCOPE_FILES["test_cases"]
        self.inventory.append({"artifact": "test_cases", "rel": IN_SCOPE_FILES["test_cases"],
                               "sha256": sha256_file(tc_path) if tc_path.is_file() else None,
                               "bytes": tc_path.stat().st_size if tc_path.is_file() else None})

    def _load(self, key):
        rel = IN_SCOPE_FILES[key]
        path = self.root / rel
        entry = {"artifact": key, "rel": rel, "sha256": None, "bytes": None, "error": None}
        self.inventory.append(entry)
        if not path.is_file():
            entry["error"] = "missing"
            self.errors.append((rel, "missing"))
            return None
        value, entry["sha256"], entry["error"] = load_json(path)
        entry["bytes"] = path.stat().st_size
        if entry["error"]:
            self.errors.append((rel, entry["error"]))
        return value

    def _load_csv(self, key):
        rel = IN_SCOPE_FILES[key]
        path = self.root / rel
        entry = {"artifact": key, "rel": rel, "sha256": None, "bytes": None, "error": None}
        self.inventory.append(entry)
        if not path.is_file():
            entry["error"] = "missing"
            return []
        entry["sha256"], entry["bytes"] = sha256_file(path), path.stat().st_size
        with open(path, encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))

    @property
    def br(self) -> dict:
        items = (self.br_doc or {}).get("business_requirements") or []
        return items[0] if items else {}

    @property
    def scenarios(self) -> list:
        return (self.scenarios_doc or {}).get("scenarios") or []

    def iter_test_cases(self):
        path = self.root / IN_SCOPE_FILES["test_cases"]
        for line_no, value, error in iter_jsonl(path):
            if error or not isinstance(value, dict):
                yield TestCase({"id": f"<line {line_no}>", "_parse_error": error or "not an object"}, line_no)
                continue
            yield build_steps(TestCase(value, line_no), self.root)


def is_denied(rel: str) -> bool:
    rel = rel.replace("\\", "/")
    return any(rel == d or (d.endswith("/") and rel.startswith(d)) for d in DENYLIST)
