"""Seeded-mutant self-test: copies a sample of pilot test cases and their TD files OUTSIDE the delivery, applies one
known mutation per file (per rule family), runs L1 and measures per-family detection at the mutated location.
Target: >= 95% detection for every family that has a mutation operator."""

import collections
import json
import os
import random
import shutil
import stat
import tempfile
from pathlib import Path

from . import rulebook
from .engine import run_l1
from .jsonio import load_json, pointer
from .model import Delivery
from .paths import DEFAULT_OUTPUT_ROOT

SEED = 20261213
PER_OPERATOR = 10
TARGET = 0.95


def _num(v, delta, width=None):
    s = str(v)
    return str(int(s) + delta).zfill(width or len(s)) if s.isdigit() else "9" * (width or 3)


# (family, operator name, segment type or "header", path inside the segment, mutate(value) -> new value)
TD_OPERATORS = [
    ("MSG", "number_of_segments_plus_one", "header", ("NumberofSegments",), lambda v: _num(v, 1, 2)),
    ("MSG", "segment100_length_plus_seven", "100", ("SegmentLength",), lambda v: _num(v, 7)),
    ("FLD", "sequence_number_bad_charset_length", "100", ("SequenceNumber",), lambda v: "12AB5"),
    ("FLD", "card_type_wrong_length", "100", ("PromptCode", "CardType"), lambda v: "02"),
    ("VI", "vi_length_plus_one", "111", ("VariableInformationSection", 0, "VariableInformationLength"), lambda v: _num(v, 1, 3)),
    ("VI", "segment111_length_plus_five", "111", ("SegmentLength",), lambda v: _num(v, 5)),
    ("EMV", "chip_data_length_plus_two", "130", ("EMVChipDataLength",), lambda v: _num(v, 2)),
    ("EMV", "card_sequence_number_width", "130", ("EMVCardSequenceNumber",), lambda v: "1"),
    ("EMV", "segment130_length_plus_three", "130", ("SegmentLength",), lambda v: _num(v, 3, 4)),
    ("PRD", "segment102_length_plus_three", "102", ("SegmentLength",), lambda v: _num(v, 3)),
    ("TOT", "segment105_length_plus_three", "105", ("SegmentLength",), lambda v: _num(v, 3)),
]


def _get(seg, path):
    node = seg
    for p in path:
        node = node[p]
    return node


def _set(seg, path, value):
    node = seg
    for p in path[:-1]:
        node = node[p]
    node[path[-1]] = value


def _rmtree(path: Path):
    def force(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        func(p)
    if path.exists():
        shutil.rmtree(path, onexc=force)


def run_mutants(br_root: Path, out_root: Path = None) -> dict:
    br_root = Path(br_root)
    result_dir = Path(out_root or DEFAULT_OUTPUT_ROOT) / br_root.name / "data"
    work = Path(tempfile.gettempdir()) / "atl105-selftest"
    target = work / br_root.name
    _rmtree(target)
    (target / "test_data").mkdir(parents=True)
    (target / "test_cases").mkdir(parents=True)
    shutil.copytree(br_root / "requirements_scenarios", target / "requirements_scenarios", copy_function=shutil.copyfile,
                    ignore=shutil.ignore_patterns("validation_report.json", "open_pair_questions.*",
                                                  "excluded_combinations.csv", "*.md", "*.csv", "business_scenarios.csv",
                                                  "scenario_supporting_rules.csv"))
    shutil.copyfile(br_root / "requirements_scenarios" / "follow_on_leg_combinations.csv",
                    target / "requirements_scenarios" / "follow_on_leg_combinations.csv")

    rng = random.Random(SEED)
    lines = {}
    positives = []
    with open(br_root / "test_cases" / "test_cases.jsonl", encoding="utf-8-sig") as stream:
        for line in stream:
            tc = json.loads(line)
            lines[tc["id"]] = line
            if str(tc.get("polarity")).lower() == "positive":
                positives.append(tc)
    # candidate (tc, rel) pairs per operator, only positive test cases, one mutation per file
    used_files, chosen, expectations = set(), {}, []
    for family, name, seg_type, path, fn in TD_OPERATORS:
        cands = []
        for tc in positives:
            refs = tc.get("test_data_leg_files") or ([tc["test_data_file"]] if tc.get("test_data_file") else [])
            for rel in refs:
                if rel in used_files:
                    continue
                doc, _, err = load_json(br_root.joinpath(*rel.split("/")))
                if err:
                    continue
                msg_name = next(iter(doc))
                msg = doc[msg_name]
                seg_key = None
                if seg_type == "header":
                    seg_key, seg = None, msg
                else:
                    for k, v in msg.items():
                        if isinstance(v, dict) and str(v.get("SegmentType")) == seg_type:
                            seg_key, seg = k, v
                if seg_type != "header" and seg_key is None:
                    continue
                try:
                    _get(seg, path)
                except (KeyError, IndexError, TypeError):
                    continue
                cands.append((tc["id"], rel, msg_name, seg_key))
        for tc_id, rel, msg_name, seg_key in rng.sample(cands, min(PER_OPERATOR, len(cands))):
            used_files.add(rel)
            chosen.setdefault(tc_id, [])
            ptr = pointer(msg_name, *([seg_key] if seg_key else []), *path)
            expectations.append({"family": family, "operator": name, "tc_id": tc_id, "file": rel, "pointer": ptr,
                                 "seg_type": seg_type, "path": path, "fn": fn, "seg_key": seg_key})
    # copy every referenced TD file of the chosen test cases, then apply the mutations
    for tc_id in chosen:
        tc = json.loads(lines[tc_id])
        for rel in tc.get("test_data_leg_files") or [tc["test_data_file"]]:
            shutil.copyfile(br_root.joinpath(*rel.split("/")), target.joinpath(*rel.split("/")))
    for ex in expectations:
        path = target.joinpath(*ex["file"].split("/"))
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
        msg = doc[next(iter(doc))]
        seg = msg if ex["seg_type"] == "header" else msg[ex["seg_key"]]
        before = _get(seg, ex["path"])
        after = ex["fn"](before)
        if after == before:
            after = after + "9"
        _set(seg, ex["path"], after)
        ex["before"], ex["after"] = before, after
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
    with open(target / "test_cases" / "test_cases.jsonl", "w", encoding="utf-8") as out:
        for tc_id in chosen:
            out.write(lines[tc_id] if lines[tc_id].endswith("\n") else lines[tc_id] + "\n")

    rules = rulebook.load_rules()
    ok, _ = rulebook.runnable(rules, rulebook.verify_quotes(rules))
    result = run_l1(Delivery(target), ok)
    hits = collections.defaultdict(set)
    fam = {r["rule_id"]: r["family"] for r in rules}
    for f in result.findings + result.suppressed:
        hits[(f.file, f.json_pointer)].add(fam.get(f.rule_id))
    per_family = collections.defaultdict(lambda: {"mutants": 0, "detected": 0, "missed": []})
    for ex in expectations:
        row = per_family[ex["family"]]
        row["mutants"] += 1
        if ex["family"] in hits.get((ex["file"], ex["pointer"]), set()):
            row["detected"] += 1
        else:
            row["missed"].append(f"{ex['operator']} {ex['file']} {ex['pointer']} {ex['before']!r}->{ex['after']!r}")
    summary = {"seed": SEED, "operators": len(TD_OPERATORS), "mutants": len(expectations), "families": {}}
    for family, row in sorted(per_family.items()):
        rate = row["detected"] / row["mutants"] if row["mutants"] else 0.0
        summary["families"][family] = {"mutants": row["mutants"], "detected": row["detected"], "rate": round(rate, 3),
                                       "at_target": rate >= TARGET, "missed": row["missed"][:10]}
    summary["all_families_at_target"] = all(v["at_target"] for v in summary["families"].values())
    report = {"summary": summary, "engine_errors": result.errors[:20],
              "expectations": [{k: v for k, v in ex.items() if k != "fn"} for ex in expectations]}
    result_dir.mkdir(parents=True, exist_ok=True)
    (result_dir / "selftest_result.json").write_text(json.dumps(report, ensure_ascii=False, indent=1, default=str),
                                                     encoding="utf-8")
    _rmtree(work)
    return report
