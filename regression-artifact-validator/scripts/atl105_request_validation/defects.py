"""L2 clustering of findings, rule-level defects, stable IDs and run-to-run diffs."""

import collections
import hashlib
import random

SEVERITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}
CATEGORY_ORDER = {"TEST_DATA": 0, "TEST_DESIGN": 1, "BR_SCENARIO": 2}


def role_family(f: dict) -> str:
    if f.get("entity_kind") in ("scenario", "br"):
        return f["entity_kind"]
    return "original" if (f.get("step") or 1) == 1 else "follow-up"


def cluster_key(f: dict) -> tuple:
    return (f["br"], f["rule_id"], f.get("pattern") or "", f.get("segment") or "", f.get("sub_field") or f.get("element") or "",
            role_family(f))


def cluster_id(key: tuple) -> str:
    return "K-" + hashlib.sha1("|".join(key).encode("utf-8")).hexdigest()[:10]


def build_clusters(findings: list, summaries: dict, seed: int = 20261213) -> dict:
    """Group findings into homogeneous clusters (same BR, rule, failure pattern, segment, element and step-role
    family) and pick up to three stratified examples per cluster for the AI cluster review."""
    groups = collections.defaultdict(list)
    for f in findings:
        key = cluster_key(f)
        f["cluster_id"] = cluster_id(key)
        groups[key].append(f)
    rng = random.Random(seed)
    clusters = {}
    for key, items in groups.items():
        cid = cluster_id(key)
        examples = [items[0]]
        strata = collections.defaultdict(list)
        for f in items[1:]:
            s = summaries.get(f.get("tc_id")) or {}
            strata[(s.get("polarity"), s.get("test_type"), f.get("role"))].append(f)
        first = summaries.get(items[0].get("tc_id")) or {}
        first_stratum = (first.get("polarity"), first.get("test_type"), items[0].get("role"))
        others = [k for k in sorted(strata, key=str) if k != first_stratum]
        if others:
            examples.append(rng.choice(strata[rng.choice(others)]))
        rest = [f for f in items if f not in examples]
        if rest:
            examples.append(rng.choice(rest))
        clusters[cid] = {
            "cluster_id": cid, "br": key[0], "rule_id": key[1], "pattern": key[2], "segment": key[3],
            "element": key[4], "role_family": key[5], "instances": len(items),
            "tcs": len({f.get("tc_id") for f in items if f.get("tc_id")}),
            "files": len({f.get("file") for f in items if f.get("file")}),
            "homogeneous": True, "example_instance_ids": [e["instance_id"] for e in examples],
            "l2_verdict": None, "l2_reason": None, "l2_reviewer": None, "l2_quote_verified": None,
        }
    return clusters


def defect_id(rule_id: str) -> str:
    return "D-" + rule_id.replace("REQ-", "", 1)


def build_defects(findings: list, rules: dict, clusters: dict) -> list:
    by_rule = collections.defaultdict(list)
    for f in findings:
        by_rule[f["rule_id"]].append(f)
    defects = []
    for rid, items in by_rule.items():
        rule = rules[rid]
        cl = sorted({f["cluster_id"] for f in items})
        verdicts = [clusters[c].get("l2_verdict") for c in cl]
        defects.append({
            "defect_id": defect_id(rid), "rule_id": rid, "family": rule["family"], "category": rule["category"],
            "severity": rule["severity"], "headline": rule["texts"]["headline"], "instances": len(items),
            "tcs": sorted({f["tc_id"] for f in items if f.get("tc_id")}),
            "files": sorted({f["file"] for f in items if f.get("file") and f.get("entity_kind") == "td"}),
            "entities": sorted({f["entity"] for f in items if f.get("entity")}),
            "clusters": cl, "l2_status": "CONFIRMED" if verdicts and all(v == "CONFIRMED" for v in verdicts)
            else ("PENDING" if any(v is None for v in verdicts) else "MIXED"),
        })
    defects.sort(key=lambda d: (SEVERITY_ORDER[d["severity"]], CATEGORY_ORDER[d["category"]], -d["instances"],
                                d["rule_id"]))
    for n, d in enumerate(defects, 1):
        d["number"] = n
    return defects


def diff_runs(current: list, previous: list) -> dict:
    """Compare instance ids of two runs. Returns per-defect New / Still present / Fixed counts."""
    cur = {f["instance_id"]: f for f in current}
    prev = {f["instance_id"]: f for f in previous}
    out = collections.defaultdict(lambda: {"new": 0, "still_present": 0, "fixed": 0})
    for iid, f in cur.items():
        out[defect_id(f["rule_id"])]["still_present" if iid in prev else "new"] += 1
    for iid, f in prev.items():
        if iid not in cur:
            out[defect_id(f["rule_id"])]["fixed"] += 1
    return dict(out)
