"""total_Consildated_BR_Defect.md / .html: every unique defect of a run once, with every BR and test case it occurs in.

Written by every run, after the per-BR sheets, from the per-BR results of the output folder only. Layout: Item / Value
header, reading guide, confirmation gates, "Defect numbers in this sheet", "Defects per BR" and one 5-column section per
unique defect (the per-BR format, with every BR listed in the second column). Defects are numbered by severity, then
number of BRs, then defect ID; a defect found in several BRs is listed once. Nothing is typed by hand.
"""

import collections
import datetime
import html
from pathlib import Path

from . import ENGINE_NAME, ENGINE_VERSION
from .reportdata import EXCLUDED_SOURCES, SCOPE_STATEMENT, ReportData
from .sheet import (HT, MD, SPEC_NAME, TH, _kv_table, _rel, assemble, consolidated_index_row, consolidated_section,
                    defects_by_id, dev_status_row, gates, reading_guide)

MD_NAME, HTML_NAME = "total_Consildated_BR_Defect.md", "total_Consildated_BR_Defect.html"


def per_br_rows(rds, number, root, md_links):
    """One row per BR with its defects in this sheet's numbering; the total row is the sum of the per-BR sheets."""
    head = ("#", "BR", "Program", "Total defects", "Defect numbers in this sheet", "Test cases with defects")
    rows = ["<table>", "<thead>", "<tr>"] + [TH.format(h) for h in head] + ["</tr>", "</thead>", "<tbody>"]
    tot = collections.Counter()
    for i, rd in enumerate(sorted(rds, key=lambda r: r.br), 1):
        ds = rd.reported_defects()
        by_n = {number[d["defect_id"]]: d["defect_id"] for d in ds}
        tcs = len({t for d in ds for t in d["tcs"]})
        cell = " · ".join(f"{n} <code>{by_n[n]}</code>" for n in sorted(by_n)) or (
            "No defect" + ("" if rd.counts.get("test_data_files") else " (this BR has no test data files)"))
        program = ",".join(((rd.record.get("delivery") or {}).get("selection") or {}).get("program") or [])
        href = _rel(root, rd.br_dir / ("Defect_Report.md" if md_links else "Defect_Report.html"))
        rows.append(f"<tr><td>{i}</td><td><a href=\"{html.escape(href)}\">{HT.t(rd.br)}</a></td><td>{HT.t(program)}</td>"
                    f"<td>{len(ds)}</td><td>{cell}</td><td>{tcs:,}</td></tr>")
        tot.update(entries=len(ds), tcs=tcs, with_defects=int(bool(ds)))
    rows.append(f"<tr><td></td><td><b>Total ({len(rds)} BRs)</b></td><td></td><td><b>{tot['entries']:,}</b></td>"
                f"<td><b>{len(number)} unique defect numbers</b></td><td><b>{tot['tcs']:,}</b></td></tr>")
    return "\n".join(rows + ["</tbody>", "</table>"]), tot


def render_total(rds, run_name, F, root) -> str:
    md_links = F.kind == "md"
    by_id, order = defects_by_id(rds)
    number = {k: n for n, k in enumerate(order, 1)}
    per_br, tot = per_br_rows(rds, number, root, md_links)
    cat = collections.Counter(by_id[k][0][1]["category"] for k in order)
    sev = collections.Counter(by_id[k][0][1]["severity"] for k in order)
    dev_all, dev_reasons, dev_def_reasons, n_def = collections.Counter(), collections.Counter(), collections.Counter(), 0
    for rd in rds:
        s, r = rd.dev_status()
        dev_all.update(s)
        dev_reasons.update(r)
        dt = sorted({t for d in rd.reported_defects() for t in d["tcs"]})
        n_def += len(dt)
        dev_def_reasons.update(rd.dev_status(dt)[1])
    title = f"{run_name}: total_Consildated_BR_Defect - {len(order)} unique defects ({SPEC_NAME} 2026-5)"
    rows = [
        ("Run", f"{F.t(run_name)} - {len(rds)} BRs, each validated separately from only this run's own files"),
        ("Test cases / test data", f"{sum(rd.counts.get('test_cases', 0) for rd in rds):,} TCs across the {len(rds)} BRs; "
                                   f"{sum(rd.counts.get('test_data_files', 0) for rd in rds):,} test data files"),
        ("DEV status of the test cases", dev_status_row(dev_all, dev_reasons, sum(dev_all.values()), dev_def_reasons, n_def, F)),
        ("Specification", F.b(SPEC_NAME) + " - BUYPASS Platform ATL105 Message Format Specifications " + F.b("2026-5") +
         "; every quoted sentence below was found word for word on the cited PDF page"),
        ("Not used", F.t(EXCLUDED_SOURCES)), ("Scope", F.t(SCOPE_STATEMENT)),
        ("How the defects were found", "Deterministic rules on 100% of every BR's test data files and test cases; every failure pattern "
         "AI-reviewed against the cited page; rejected patterns are listed per BR under \"Not defects\" and not counted"),
        ("Result", F.b(f"{len(order)} unique defects") + f" ({cat['TEST_DATA']} test data · {cat['TEST_DESIGN']} test design · "
         f"{cat['BR_SCENARIO']} BR / scenario); High {sev['High']} · Medium {sev['Medium']} · Low {sev['Low']}. A defect that "
         f"repeats in several BRs is listed once here (Scope \"Common - k of {len(rds)} BRs\"); the per-BR sheets hold "
         + F.b(f"{tot['entries']:,} BR-level defect entries") + f" ({tot['with_defects']} BRs with defects, "
         f"{len(rds) - tot['with_defects']} without); {tot['tcs']:,} test cases affected. See \"Defects per BR\" below"),
        ("Per-BR defect sheets (all defects)", " • ".join(
            F.link(F.t(rd.br), _rel(root, rd.br_dir / ("Defect_Report.md" if md_links else "Defect_Report.html"))) for rd in rds)),
        ("Signs used in the examples", "❌ = actual value that breaks the rule · ✅ = the value ATL105 2026-5 requires (comment on the "
         "same line) · bold TC = the worked example"),
    ]
    th = [TH.format(h) for h in ("#", "Defect", "Defect type", "Severity", "Scope", "Test cases")]
    index = (["<table>", "<thead>", "<tr>"] + th + ["</tr>", "</thead>", "<tbody>"]
             + [consolidated_index_row(number[k], k, by_id[k], len(rds)) for k in order] + ["</tbody>", "</table>"])
    parts = [("h1", F.t(title)), ("raw", _kv_table(rows, F)), ("raw", reading_guide(F)), ("raw", gates(F)),
             ("h2", "Defect numbers in this sheet"), ("raw", "\n".join(index)),
             ("h2", "Defects per BR (how the unique defects add up to the per-BR sheets)"),
             ("raw", "Each row is one BR: its number of defects and, in this sheet's numbering, every defect number; the BR link "
                     "opens its per-BR sheet with all of them.\n\n" + per_br)]
    for k in order:
        parts += consolidated_section(number[k], by_id[k], len(rds), F, root)
    parts.append(("raw", f"Generated by {ENGINE_NAME} {ENGINE_VERSION} · "
                         f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC"))
    return assemble(title, parts, F)


def write_total(root: Path, delivery: Path, rds=None) -> dict:
    """Write both files into the run folder; rds are the folder's ReportData (loaded here when not given)."""
    root = Path(root)
    if rds is None:
        rds = [ReportData(p, Path(delivery)) for p in sorted(root.iterdir()) if (p / "data" / "run_record.json").is_file()]
    run_name = Path(delivery).name
    (root / MD_NAME).write_text(render_total(rds, run_name, MD, root), encoding="utf-8")
    (root / HTML_NAME).write_text(render_total(rds, run_name, HT, root), encoding="utf-8")
    by_id, order = defects_by_id(rds)
    return {"brs": len(rds), "unique": len(order), "entries": sum(len(v) for v in by_id.values()),
            "md": str(root / MD_NAME), "html": str(root / HTML_NAME)}
