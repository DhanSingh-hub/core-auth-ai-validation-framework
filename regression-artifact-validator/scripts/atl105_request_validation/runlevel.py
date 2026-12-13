"""Run-level outputs: rule book review, pending-review digest (input for the AI reviewer) and run summary."""

import collections
import json
from pathlib import Path

from .defects import defect_id
from .jsonio import load_json, resolve_pointer
from .pipeline import read_json, read_jsonl, write_json
from .rulebook import CATEGORY_LABELS


def _md(x) -> str:
    return ("" if x is None else str(x)).replace("|", "\\|").replace("\n", " ")


def render_rulebook_review(rules, verification) -> str:
    lines = ["# Rule book review - ATL105 2026-5 request-level rules", "",
             "Every rule with its verbatim 2026-5 quotes (✅ = machine-verified on the cited PDF page), exact check semantics "
             "(including the Segment Length formulas), fixed report wording and open questions. Quarantined rules do not run.", "",
             "| Rule | Family | Type | Severity | Status | Programs | Headline |", "|---|---|---|---|---|---|---|"]
    for r in sorted(rules, key=lambda x: x["rule_id"]):
        progs = ",".join((r.get("applies_to") or {}).get("programs") or ["*"])
        lines.append(f"| [{r['rule_id']}](#{r['rule_id'].lower()}) | {r['family']} | {CATEGORY_LABELS.get(r['category'], r['category'])} | "
                     f"{r['severity']} | {r.get('status')} | {progs} | {_md(r['texts']['headline'])} |")
    for r in sorted(rules, key=lambda x: x["rule_id"]):
        lines += ["", f"<a id=\"{r['rule_id'].lower()}\"></a>", f"## {r['rule_id']} - {r['texts']['headline']}", "",
                  f"- **Family / type / severity / scope / status:** {r['family']} · {CATEGORY_LABELS.get(r['category'])} · "
                  f"{r['severity']} · `{r['scope']}` · **{r.get('status')}**",
                  f"- **Applies to:** `{_md(json.dumps(r.get('applies_to'), ensure_ascii=False))}`"
                  + (f"; negative classes exempt: `{r.get('negative_classes_exempt')}`" if r.get("negative_classes_exempt") else ""),
                  f"- **Check:** `{r['check'].get('type')}` - {_md(r['check'].get('semantics'))}",
                  f"- **Rule:** {r['texts']['rule']}", f"- **Why:** {r['texts']['why']}", f"- **Effect:** {r['texts']['effect']}",
                  f"- **Fix:** {r['texts']['fix']}", "- **Quotes:**"]
        for q, v in zip(r.get("quotes", []), verification.get(r["rule_id"], [])):
            lines.append(f"  - {'✅' if v.get('found') else '❌ NOT VERIFIED'} {q.get('section') or ''}, PDF p.{q.get('pdf_page')} "
                         f"({v.get('printed_page')}), match `{v.get('match_mode')}`: \"{q.get('text')}\"")
        for oq in r.get("open_questions", []) or []:
            lines.append(f"- **Open question:** {oq}")
    return "\n".join(lines) + "\n"


def write_pending(root: Path, delivery: Path, brs: list) -> int:
    """Digest of every failure pattern without a review decision (held back from the sheets) for the AI reviewer."""
    out, items = [], []
    for br in brs:
        data = root / br / "data"
        clusters = read_json(data / "clusters.json", {})
        pending = {cid: c for cid, c in clusters.items() if not c.get("l2_verdict")}
        if not pending:
            continue
        findings = {f["instance_id"]: f for f in read_jsonl(data / "findings.jsonl")}
        summaries = {s["tc_id"]: s for s in read_jsonl(data / "tc_summaries.jsonl")}
        program = ",".join((read_json(data / "run_record.json", {}).get("delivery") or {}).get("selection", {}).get("program") or [])
        for cid, c in sorted(pending.items(), key=lambda kv: (kv[1]["rule_id"], kv[1]["pattern"])):
            exs = []
            for iid in c["example_instance_ids"][:2]:
                f = findings.get(iid) or {}
                s = summaries.get(f.get("tc_id")) or {}
                st = next((x for x in s.get("steps", []) if x["step"] == f.get("step")), {})
                val = None
                if f.get("entity_kind") == "td":
                    doc, _, _ = load_json(delivery / br / Path(*f["file"].split("/")))
                    try:
                        v = resolve_pointer(doc, f["json_pointer"])
                        val = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, sort_keys=True)
                    except (KeyError, IndexError, TypeError, ValueError):
                        val = "(absent)"
                exs.append({"instance_id": iid, "tc_id": f.get("tc_id"), "polarity": s.get("polarity"), "test_type": s.get("test_type"),
                            "negative_class": s.get("negative_class"), "step": f.get("step"), "role": st.get("role"),
                            "code": st.get("code"), "entry_code": st.get("entry_code"), "message": st.get("td_message"),
                            "file": f.get("file"), "json_pointer": f.get("json_pointer"), "value_in_file": val,
                            "actual": f.get("actual"), "expected": f.get("expected"), "value_kind": f.get("value_kind"),
                            "note": f.get("note")})
            items.append({"br": br, "program": program, "cluster_id": cid, "rule_id": c["rule_id"], "pattern": c["pattern"],
                          "instances": c["instances"], "tcs": c["tcs"], "examples": exs})
    write_json(root / "pending_clusters.json", items)
    lines = ["# Pending review - failure patterns without an AI review decision", "",
             "These patterns are NOT in any defect sheet. Review each one against its rule's 2026-5 quotes and the example test data, "
             "then add a decision to `scripts/atl105_request_validation/rulebook/review_decisions.json` (rule_id, pattern regex, "
             "programs, verdict CONFIRMED/REJECTED, reason) and run `refresh`. If a rule misfires for a program, fix the rule "
             "(applies_to or check) instead of rejecting instance by instance.", ""]
    by_rule = collections.defaultdict(list)
    for it in items:
        by_rule[(it["rule_id"], it["program"])].append(it)
    for (rid, prog), its in sorted(by_rule.items()):
        lines.append(f"## {rid} · program {prog} · {len(its)} pattern(s) in {len({i['br'] for i in its})} BR(s), "
                     f"{sum(i['instances'] for i in its):,} occurrence(s)")
        for it in its[:6]:
            lines.append(f"- `{it['br']}` `{it['cluster_id']}` pattern `{it['pattern']}` ({it['instances']:,} occ, {it['tcs']:,} TC)")
            for ex in it["examples"]:
                lines.append(f"  - {ex['tc_id']} {ex['polarity']}/{ex['test_type']}/{ex['negative_class']} step {ex['step']} {ex['role']} "
                             f"code={ex['code']} entry={ex['entry_code']} {ex['message']} · `{ex['file']}` `{ex['json_pointer']}` "
                             f"file=`{_md(ex['value_in_file'])[:60]}` expected={_md(ex['expected'])[:100]} ({ex['value_kind']})")
        if len(its) > 6:
            lines.append(f"- ... {len(its) - 6} more pattern(s), see pending_clusters.json")
        lines.append("")
    (root / "Pending_Review.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(items)


def write_summary(root: Path, rows: list):
    write_json(root / "run_summary.json", rows)
    tot = collections.Counter()
    lines = ["# Run summary", "", "| BR | Program | TCs | TD files | Rules run | Defects | TCs with defects | Pending patterns | Cross-check |",
             "|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for r in sorted(rows, key=lambda x: x["br"]):
        lines.append(f"| [{r['br']}](<{r['br']}/Defect_Report.md>) | {r.get('program')} | {r.get('tcs', 0):,} | {r.get('tds', 0):,} | "
                     f"{r.get('rules_run', 0)} | {r.get('defects', 0)} | {r.get('tcs_with_defects', 0):,} | {r.get('pending', 0)} | "
                     f"{r.get('crosscheck')} |")
        for k in ("tcs", "tds", "defects", "tcs_with_defects", "pending"):
            tot[k] += r.get(k, 0) or 0
    lines.append(f"| **Total ({len(rows)} BRs)** | | **{tot['tcs']:,}** | **{tot['tds']:,}** | | **{tot['defects']}** | "
                 f"**{tot['tcs_with_defects']:,}** | **{tot['pending']}** | |")
    if rows and all("defect_ids" in r for r in rows):
        unique = len({i for r in rows for i in r["defect_ids"]})
        lines += ["", f"**{tot['defects']}** defect entries in the {len(rows)} per-BR sheets = **{unique}** unique defects in the "
                  "consolidated sheet: a defect that repeats in several BRs is counted once per BR here and once there "
                  "(see \"Defects per BR\" in Consolidated_Defect_Report.md)."]
    (root / "Run_Summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
