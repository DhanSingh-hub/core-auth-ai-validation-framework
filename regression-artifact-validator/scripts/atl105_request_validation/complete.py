"""complete_Defect_Report.md / .html: every per-BR defect sheet of a run in one document, BR1 to the last BR.

Each BR's Defect_Report.md / .html is copied verbatim (headings one level down, anchors added, MD links re-based to
the run folder). A top index lists every BR with its defect count and links to each of its defects. Nothing is
re-typed or recomputed here, so the document always equals the per-BR sheets it is built from.
"""

import html
import json
import os
import re
from pathlib import Path

MD_NAME, HTML_NAME = "complete_Defect_Report.md", "complete_Defect_Report.html"
_TITLE_BR = re.compile(r"\((BR\d+) ([^)]*)\)")
_INDEX_ROW = re.compile(r"<tr><td>(\d+)</td><td><code>(D-[A-Z]+-\d+)</code> (.*?)</td><td>(.*?)</td><td>(High|Medium|Low)</td>"
                        r"<td>([\d,]+)</td><td>([\d,]+)</td></tr>")
_MD_LINK = re.compile(r"\]\(<([^>]+)>\)")
_RESULT = re.compile(r"in ([\d,]+) test cases and ([\d,]+) test data files")


def _sheets(root: Path) -> list:
    out = []
    for br_dir in sorted(p for p in root.iterdir() if (p / "Defect_Report.md").is_file()):
        md = (br_dir / "Defect_Report.md").read_text(encoding="utf-8")
        title = md.splitlines()[0].lstrip("# ").strip()
        m = _TITLE_BR.search(title)
        number = int(m.group(1)[2:]) if m else 10 ** 6
        record = {}
        if (br_dir / "data" / "run_record.json").is_file():
            record = json.loads((br_dir / "data" / "run_record.json").read_text(encoding="utf-8"))
        selection = (record.get("delivery") or {}).get("selection") or {}
        defects = [(int(n), did, headline, cat, sev) for n, did, headline, cat, sev, _, _ in _INDEX_ROW.findall(md)]
        result = _RESULT.search(md)
        out.append({"dir": br_dir, "br": br_dir.name, "number": number, "display": m.group(1) if m else "",
                    "name": m.group(2) if m else "", "program": ",".join(selection.get("program") or []), "md": md,
                    "defects": defects, "tcs": int(result.group(1).replace(",", "")) if result else 0})
    return sorted(out, key=lambda s: (s["number"], s["br"]))


def _anchor(br, defect_id=None):
    return f"{br}-{defect_id}" if defect_id else br


def _md_body(sheet) -> str:
    br = sheet["br"]
    ids = {n: did for n, did, *_ in sheet["defects"]}

    def rebase(m):
        target = m.group(1)
        if re.match(r"^(#|[a-z]+:)", target):
            return m.group(0)
        path, _, frag = target.partition("#")
        rebased = os.path.normpath(os.path.join(br, path)).replace("\\", "/")
        return f"](<{rebased}{'#' + frag if frag else ''}>)"

    lines = []
    for line in sheet["md"].splitlines()[1:]:
        m = re.match(r"^## Defect (\d+): ", line)
        if m and int(m.group(1)) in ids:
            lines.append(f'<a id="{_anchor(br, ids[int(m.group(1))])}"></a>')
        if line.startswith("## "):
            line = "#" + line
        lines.append(_MD_LINK.sub(rebase, line))
    return "\n".join(lines).strip()


def _html_body(sheet) -> str:
    path = sheet["dir"] / "Defect_Report.html"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    body = text.split("<body>", 1)[-1].rsplit("</body>", 1)[0]
    ids = {n: did for n, did, *_ in sheet["defects"]}
    body = re.sub(r"<h1>.*?</h1>", "", body, count=1, flags=re.S)
    body = body.replace("<h2>", "<h3>").replace("</h2>", "</h3>")
    return re.sub(r"<h3>Defect (\d+): ", lambda m: (f'<a id="{_anchor(sheet["br"], ids.get(int(m.group(1))))}"></a>'
                                                    if int(m.group(1)) in ids else "") + m.group(0), body)


def _index(sheets) -> tuple:
    head = ("#", "BR", "BR folder", "Program", "Defects", "Defect numbers (links to each defect)", "Test cases with defects")
    rows = ["<table>", "<thead>", "<tr>"] + [f'<th align="left" valign="top">{h}</th>' for h in head] + ["</tr>", "</thead>", "<tbody>"]
    total_defects = total_tcs = 0
    for n, s in enumerate(sheets, 1):
        links = " · ".join(f'<a href="#{_anchor(s["br"], did)}"><code>{did}</code></a>' for _, did, *_ in s["defects"]) or "No confirmed defect"
        rows.append(f'<tr><td>{n}</td><td><a href="#{_anchor(s["br"])}">{html.escape(s["display"])}</a></td><td>{html.escape(s["br"])}</td>'
                    f'<td>{html.escape(s["program"])}</td><td>{len(s["defects"])}</td><td>{links}</td><td>{s["tcs"]:,}</td></tr>')
        total_defects += len(s["defects"])
        total_tcs += s["tcs"]
    unique = len({did for s in sheets for _, did, *_ in s["defects"]})
    rows.append(f"<tr><td></td><td><b>Total</b></td><td><b>{len(sheets)} BRs</b></td><td></td><td><b>{total_defects:,}</b></td>"
                f"<td><b>{unique} unique defect numbers</b></td><td><b>{total_tcs:,}</b></td></tr>")
    return "\n".join(rows + ["</tbody>", "</table>"]), total_defects, unique, total_tcs


def write_complete(root: Path) -> dict:
    root = Path(root)
    sheets = _sheets(root)
    if not sheets:
        return {"brs": 0}
    run_name = sheets[0]["md"].splitlines()[0].lstrip("# ").split(" - ", 1)[0]
    index, total_defects, unique, total_tcs = _index(sheets)
    with_defects = sum(1 for s in sheets if s["defects"])
    intro = (f"Every per-BR defect sheet of this run in one document, ordered by BR number ({sheets[0]['display']} to "
             f"{sheets[-1]['display']}). Each BR section is the BR's own <code>Defect_Report</code> copied verbatim - header, "
             f"how to read, confirmation gates, defect numbers, every defect with its test cases and complete example test data, "
             f"and \"Not defects\". {len(sheets)} BRs: {with_defects} with defects, {len(sheets) - with_defects} without; "
             f"<b>{total_defects:,} BR-level defect entries</b> = <b>{unique} unique defect numbers</b> (a defect that repeats in "
             f"several BRs appears in each of their sections); {total_tcs:,} test cases with defects.")
    title = f"{run_name}: complete_Defect_Report - all BR defect sheets, BR1 to the last BR (Spec BUYPASS_Platform_ATL105_Message 2026-5)"
    md_parts = [f"# {title}", intro, "## Index of BR defect sheets", index]
    for s in sheets:
        heading = f"{s['display']} {s['name']} · {s['br']} - {len(s['defects'])} defect(s)"
        md_parts += ["---", f'<a id="{_anchor(s["br"])}"></a>', f"## {heading}", _md_body(s)]
    (root / MD_NAME).write_text("\n\n".join(md_parts) + "\n", encoding="utf-8")

    first_html = (sheets[0]["dir"] / "Defect_Report.html").read_text(encoding="utf-8")
    style = re.search(r"<style>.*?</style>", first_html, re.S)
    out = [f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
           f'{style.group(0) if style else ""}</head><body>', f"<h1>{html.escape(title)}</h1>", f"<p>{intro}</p>",
           "<h2>Index of BR defect sheets</h2>", index]
    for s in sheets:
        heading = f"{s['display']} {s['name']} · {s['br']} - {len(s['defects'])} defect(s)"
        out += ["<hr>", f'<a id="{_anchor(s["br"])}"></a>', f"<h2>{html.escape(heading)}</h2>", _html_body(s)]
    (root / HTML_NAME).write_text("\n".join(out) + "\n</body></html>\n", encoding="utf-8")
    return {"brs": len(sheets), "with_defects": with_defects, "entries": total_defects, "unique": unique, "tcs": total_tcs}
