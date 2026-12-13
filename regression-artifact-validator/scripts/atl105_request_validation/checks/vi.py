"""VI family: Variable Information Data Segment (No. 111), Appendix I tables and Appendix J/Q code lists.

Every check reads only the request JSON of one test data file (td scope). Table-specific layouts are
passed in through the rule's check params so the same functions serve every BR.
"""

import datetime
import re

from ..registry import check

SEG_TYPE = "111"
SECTION = "VariableInformationSection"
IND = "VariableInformationIndicator"
VIL = "VariableInformationLength"
VI = "VariableInformation"
FINANCIAL_MESSAGES = ("Financial Transaction Request", "EMV Financial Transaction Request")
EMV_MESSAGE = "EMV Financial Transaction Request"
FORMAT_ONLY_KINDS = ("stand_in", "runtime_link")
_PLACEHOLDER = re.compile(r"<[A-Za-z_]+:[^<>]*>")
_PRINTABLE = re.compile(r"[\x20-\x7E]*")
_CHARSETS = {
    "N": re.compile(r"[0-9]*"),
    "A": re.compile(r"[A-Za-z ]*"),
    "AN": re.compile(r"[\x20-\x7E]*"),
    "ANS": re.compile(r"[\x20-\x7E]*"),
}


# --- helpers -----------------------------------------------------------------------------------
def _text(value) -> str:
    if value is None:
        return ""
    return value if isinstance(value, str) else str(value)


def is_placeholder(value) -> bool:
    return isinstance(value, str) and bool(_PLACEHOLDER.fullmatch(value.strip()))


def segment_111(td):
    seg_key, seg = td.segment(SEG_TYPE)
    return seg_key, seg


def section_items(seg) -> list:
    items = (seg or {}).get(SECTION)
    return [it if isinstance(it, dict) else {} for it in items] if isinstance(items, list) else []


def tables(seg) -> dict:
    """table id -> [(item_index, item)] in segment order."""
    out = {}
    for i, it in enumerate(section_items(seg)):
        out.setdefault(_text(it.get(IND)), []).append((i, it))
    return out


def first_value(seg, table_id):
    rows = tables(seg).get(table_id) or []
    return (rows[0][0], _text(rows[0][1].get(VI))) if rows else (None, None)


def prompt_code(td):
    """(transaction type code, card type code) from the Standard Message Data Segment Prompt Code."""
    _, s100 = td.segment("100")
    pc = (s100 or {}).get("PromptCode")
    if isinstance(pc, dict):
        return _text(pc.get("TransactionType")), _text(pc.get("CardType"))
    pc = _text(pc)
    return (pc[:1], pc[1:]) if pc else ("", "")


def network(ctx) -> str:
    net = (ctx.tc.dimensions or {}).get("network") if ctx.tc is not None else None
    if not net:
        sel = (ctx.delivery.br or {}).get("selection") or {}
        nets = sel.get("network") or []
        net = nets[0] if len(nets) == 1 else None
    return _text(net).upper()


def is_emv_request(td) -> bool:
    return td.message_name == EMV_MESSAGE or "130" in td.segment_types()


def is_follow_on(step) -> bool:
    return bool((step.leg or {}).get("follow_on"))


def vi_kind(step, seg_key, index) -> str:
    return step.value_kind(seg_key, SECTION, index, VI)


def parse_subtables(data: str, id_width: int, len_width: int):
    """Split 'ID LEN DATA ID LEN DATA ...' -> ([(id, declared_len, data)], error or None)."""
    out, pos = [], 0
    while pos < len(data):
        head = data[pos:pos + id_width + len_width]
        if len(head) < id_width + len_width:
            return out, f"truncated sub-table header at position {pos + 1}"
        sid, slen = head[:id_width], head[id_width:]
        if not slen.isdigit():
            return out, f"sub-table {sid!r} length {slen!r} is not numeric"
        n = int(slen)
        body = data[pos + id_width + len_width:pos + id_width + len_width + n]
        if n == 0 or len(body) < n:
            return out, f"sub-table {sid!r} declares length {n} but {len(body)} character(s) follow"
        out.append((sid, n, body))
        pos += id_width + len_width + n
    return out, None


def valid_ddmmccyy(value: str) -> bool:
    if not re.fullmatch(r"[0-9]{8}", value or ""):
        return False
    try:
        datetime.date(int(value[4:8]), int(value[2:4]), int(value[0:2]))
    except ValueError:
        return False
    return True


def _item_ptr(td, seg_key, index, field):
    return td.ptr(seg_key, SECTION, index, field)


def _fixed_width(value, width):
    """Length a value occupies once rendered; placeholders count at the element's fixed width."""
    return width if is_placeholder(value) else len(_text(value))


def section_length(items):
    """Bytes of the repeated section incl. the Field Separator that follows the last repetition.

    Returns (length, uses_placeholder_width, unknown) - unknown when a Variable Information is a placeholder."""
    total, placeholder, unknown = 0, False, False
    for it in items:
        ind, vil, vi = it.get(IND), it.get(VIL), it.get(VI)
        if is_placeholder(vi):
            unknown = True
        placeholder = placeholder or is_placeholder(ind) or is_placeholder(vil)
        total += _fixed_width(ind, 3) + _fixed_width(vil, 3) + len(_text(vi))
    return total + (1 if items else 0), placeholder, unknown


# --- REQ-VI-001 Segment Length ---------------------------------------------------------------------
@check("REQ-VI-001")
def segment_length_111(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    items = section_items(seg)
    sec_len, placeholder, unknown = section_length(items)
    if unknown:
        return
    header = ctx.params.get("header_bytes", 8)  # Segment Type (3) + FS + Segment Length (3) + FS
    expected = header + sec_len
    width = ctx.params.get("width", 3)
    exp_text = str(expected).zfill(width)
    actual = seg.get("SegmentLength")
    act_text = _text(actual)
    if act_text == exp_text:
        return
    if not (act_text.isdigit() and len(act_text) == width):
        pattern = f"not-{width}-digits" if not (act_text.isdigit() and int(act_text) == expected) else "not-zero-padded"
    else:
        delta = int(act_text) - expected
        pattern = f"delta={delta:+d}"
    note = (f"expected {header} (Segment Type + FS + Segment Length + FS) + {sec_len - 1} (repetitions: "
            f"indicator + length + data) + 1 (final FS) = {expected}")
    if placeholder:
        note += "; placeholder values counted at their fixed 3-character width"
        pattern += ";placeholder-in-section"
    yield ctx.finding(pointer=td.ptr(seg_key, "SegmentLength"), actual=act_text if actual is not None else "(absent)",
                      expected=exp_text, corrected=exp_text, segment=seg_key, element="SegmentLength",
                      note=note, pattern=pattern)


# --- REQ-VI-002 Variable Information Length ---------------------------------------------------------
@check("REQ-VI-002")
def variable_information_length(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    for i, it in enumerate(section_items(seg)):
        vi = _text(it.get(VI))
        if vi == "" or is_placeholder(vi):
            continue
        vil = it.get(VIL)
        vil_text = _text(vil)
        expected = str(len(vi)).zfill(3)
        if vil_text == expected:
            continue
        if is_placeholder(vil):
            pattern = "placeholder-instead-of-length"
        elif not re.fullmatch(r"[0-9]{3}", vil_text):
            pattern = "not-3-digits" if vil is not None else "absent"
        else:
            pattern = "length-mismatch"
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VIL), actual=vil_text if vil is not None else "(absent)",
                          expected=expected, corrected=expected, segment=seg_key, element=SECTION, item_index=i,
                          sub_field=VIL, note=f"Table {_text(it.get(IND))}: Variable Information has {len(vi)} character(s)",
                          pattern=pattern)


# --- REQ-VI-003 Variable Information Indicator ----------------------------------------------------
@check("REQ-VI-003")
def variable_information_indicator(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    valid = set(ctx.params.get("valid_table_ids") or ())
    items = section_items(seg)
    if not items:
        yield ctx.finding(pointer=td.ptr(seg_key, SECTION), actual="(no repetition)",
                          expected="at least one Variable Information Section repetition", segment=seg_key,
                          element=SECTION, sub_field=IND, note="Fields 3-5 are required", pattern="no-repetition")
        return
    for i, it in enumerate(items):
        ind = it.get(IND)
        text = _text(ind)
        if text in valid:
            continue
        if text.strip() == "":
            pattern = "empty" if ind is not None else "absent"
        elif len(text) != 3:
            pattern = "not-3-characters"
        else:
            pattern = "not-an-appendix-i-table-id"
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, IND), actual=text if ind is not None else "(absent)",
                          expected="3-character Appendix I table id", segment=seg_key, element=SECTION,
                          item_index=i, sub_field=IND, pattern=pattern)


# --- REQ-VI-004 Variable Information populated -----------------------------------------------------
@check("REQ-VI-004")
def variable_information_populated(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    for i, it in enumerate(section_items(seg)):
        vi = it.get(VI)
        if _text(vi) != "":
            continue
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual="" if vi is not None else "(absent)",
                          expected="1-982 characters of table data", segment=seg_key, element=SECTION,
                          item_index=i, sub_field=VI, note=f"Table {_text(it.get(IND))}",
                          pattern="empty" if vi is not None else "absent")


# --- REQ-VI-005 size limits ------------------------------------------------------------------------
@check("REQ-VI-005")
def segment_111_size(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    p = ctx.params
    items = section_items(seg)
    sec_len, _, unknown = section_length(items)
    if not unknown and sec_len > p.get("max_section", 991):
        yield ctx.finding(pointer=td.ptr(seg_key, SECTION), actual=str(sec_len),
                          expected=f"<= {p.get('max_section', 991)} bytes", segment=seg_key, element=SECTION,
                          note="repeated section incl. the final Field Separator", pattern="section-too-long")
    for i, it in enumerate(items):
        vi = _text(it.get(VI))
        if len(vi) > p.get("max_data", 982):
            yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual=f"{len(vi)} characters",
                              expected=f"<= {p.get('max_data', 982)} characters", segment=seg_key, element=SECTION,
                              item_index=i, sub_field=VI, pattern="data-too-long")


# --- REQ-VI-006 duplicate table ids (quarantined) ---------------------------------------------------
@check("REQ-VI-006")
def duplicate_table_ids(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    for tid, rows in tables(seg).items():
        if tid and len(rows) > 1:
            i = rows[1][0]
            yield ctx.finding(pointer=_item_ptr(td, seg_key, i, IND), actual=f"table {tid} x{len(rows)}",
                              expected="each table id once", segment=seg_key, element=SECTION, item_index=i,
                              sub_field=IND, pattern="duplicate-table-id")


# --- REQ-VI-007 Tables 005 and 031 in every financial transaction --------------------------------
@check("REQ-VI-007")
def mandatory_tables(ctx):
    td = ctx.step.td
    required = list(ctx.params.get("required_tables") or ())
    seg_key, seg = segment_111(td)
    if seg is None:
        yield ctx.finding(pointer=td.ptr("Variable Information Data Segment"), actual="(segment 111 absent)",
                          expected="Segment 111 with Table(s) " + ", ".join(required),
                          segment="Variable Information Data Segment", element=None,
                          note="the mandatory tables travel in Segment 111", pattern="segment-absent")
        return
    have = tables(seg)
    missing = [t for t in required if t not in have]
    if missing:
        yield ctx.finding(pointer=td.ptr(seg_key, SECTION), actual="tables: " + ",".join(sorted(t for t in have if t)),
                          expected="Table(s) " + ", ".join(missing) + " present", segment=seg_key, element=SECTION,
                          note="missing " + ",".join(missing), pattern="missing-" + "-".join(missing))


# --- context predicates shared by the COF rules ------------------------------------------------------
def subtable_value(seg, table_id, sub_id, id_width, len_width):
    """Value of a sub-table inside a table (first occurrence) or None."""
    _, data = first_value(seg, table_id)
    if not data:
        return None
    subs, _ = parse_subtables(data, id_width, len_width)
    for sid, _, body in subs:
        if sid == sub_id:
            return body
    return None


def cof_indicator(seg):
    return subtable_value(seg, "032", "08", 2, 3)


def initiator(seg):
    return subtable_value(seg, "049", "02", 2, 1)


def pan_entry_mode(seg):
    _, v = first_value(seg, "005")
    return v[:2] if v else None


def is_subsequent_cof(seg) -> bool:
    return cof_indicator(seg) == "C" or pan_entry_mode(seg) == "10"


# --- REQ-VI-008 Table 030 for EMV and Credential on File transactions ------------------------------
@check("REQ-VI-008")
def pos_condition_code_required(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    if "030" in tables(seg):
        return
    reasons = []
    if is_emv_request(td):
        reasons.append("emv")
    if is_subsequent_cof(seg):
        reasons.append("credential-on-file")
    if reasons:
        yield ctx.finding(pointer=td.ptr(seg_key, SECTION), actual="Table 030 absent", expected="Table 030 present",
                          segment=seg_key, element=SECTION, note="context: " + ",".join(reasons),
                          pattern="missing-030:" + "+".join(reasons))


# --- REQ-VI-009 Table 049 sub-table 02 on subsequent COF ---------------------------------------------
@check("REQ-VI-009")
def transaction_initiation_indicator_required(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None or not is_subsequent_cof(seg):
        return
    rows = tables(seg).get("049") or []
    if not rows:
        yield ctx.finding(pointer=td.ptr(seg_key, SECTION), actual="Table 049 absent",
                          expected="Table 049 with sub-table 02 (M or C)", segment=seg_key, element=SECTION,
                          pattern="missing-049")
        return
    if initiator(seg) is None:
        i, it = rows[0]
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual=_text(it.get(VI)),
                          expected="Table 049 data containing sub-table 02 (M or C)", segment=seg_key, element=SECTION,
                          item_index=i, sub_field=VI, pattern="missing-049-sub-table-02")


# --- REQ-VI-010 POS Entry Mode 10 on subsequent COF ---------------------------------------------------
@check("REQ-VI-010")
def entry_mode_10_on_subsequent_cof(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None or cof_indicator(seg) != "C":
        return
    i, v = first_value(seg, "005")
    if i is None or v[:2] == "10":
        return
    yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual=v, expected="10x (PAN Entry Mode 10)",
                      segment=seg_key, element=SECTION, item_index=i, sub_field=VI,
                      corrected="10" + v[2:3] if len(v) == 3 else None, pattern="cof-C-without-entry-mode-10")


# --- REQ-VI-011 MasterCard COF: Table 056 sub-table 09 -------------------------------------------------
@check("REQ-VI-011")
def mastercard_mit_cit_category(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    p = ctx.params
    if seg is None or network(ctx) not in set(p.get("networks") or ()):
        return
    cof = cof_indicator(seg)
    if cof is None and pan_entry_mode(seg) != "10":
        return
    rows = tables(seg).get("056") or []
    value = subtable_value(seg, "056", "09", 2, 2)
    if value is None:
        if rows:
            i, it = rows[0]
            ptr, kw = _item_ptr(td, seg_key, i, VI), dict(item_index=i, sub_field=VI)
            actual = _text(it.get(VI))
        else:
            ptr, kw, actual = td.ptr(seg_key, SECTION), {}, "Table 056 absent"
        yield ctx.finding(pointer=ptr, actual=actual, expected="Table 056 with sub-table 09 (MIT/CIT category)",
                          segment=seg_key, element=SECTION, pattern="missing-056-sub-table-09", **kw)
        return
    expected = set(p.get("all_values") or ())
    who = initiator(seg)
    if who in ("C", "M"):
        expected = {v for v in expected if v.startswith(who)}
    _, special = first_value(seg, "013")
    by_type = p.get("subcategory_by_special_payment") or {}
    if special in by_type:
        expected = {v for v in expected if v[1:] in by_type[special]}
    elif cof == "C" or pan_entry_mode(seg) == "10":
        expected = {v for v in expected if v[1:] in (p.get("unscheduled_subcategories") or ())}
    if value in expected:
        return
    i, _ = tables(seg)["056"][0]
    yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual=value,
                      expected=" or ".join(sorted(expected)) if expected else "a valid MIT/CIT category",
                      segment=seg_key, element=SECTION, item_index=i, sub_field=VI,
                      note=f"initiator(049/02)={who!r} special payment(013)={special!r} COF indicator(032/08)={cof!r}",
                      pattern="mit-cit-category-mismatch")


# --- REQ-VI-012 recurring / installment COF indicators ----------------------------------------------
@check("REQ-VI-012")
def recurring_installment_cof_indicators(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    _, special = first_value(seg, "013")
    cof = cof_indicator(seg)
    who = initiator(seg)
    if special not in ("R", "I") or cof is None or who not in ("C", "M"):
        return
    want = {"C": "I", "M": "C"}[who]
    if cof != want:
        i, it = tables(seg)["032"][0]
        data = _text(it.get(VI))
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual=data,
                          expected=f"sub-table 08 = {want}", corrected=data.replace("08001" + cof, "08001" + want, 1),
                          segment=seg_key, element=SECTION, item_index=i, sub_field=VI,
                          note=f"Table 013={special}, Table 049 sub-table 02={who}",
                          pattern=f"{'cit' if who == 'C' else 'mit'}-{special}-with-08={cof}")
    rows = tables(seg).get("004") or []
    if rows:
        i, it = rows[0]
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, IND), actual="Table 004 present",
                          expected="no card verification data (Table 004)", segment=seg_key, element=SECTION,
                          item_index=i, sub_field=IND, note=f"Table 013={special}, initiator={who}",
                          pattern="cvv2-on-recurring-installment-cof")


# --- REQ-VI-020..042 Appendix I table data layouts ----------------------------------------------------
def _check_charset(value, charset):
    rx = _CHARSETS.get((charset or "ANS").upper())
    return rx is None or bool(rx.fullmatch(value))


def _subtable_problems(data, spec, content):
    problems = []
    subs, err = parse_subtables(data, spec.get("id_width", 2), spec.get("len_width", 2))
    if err:
        problems.append(("sub-table-structure", err))
    id_range = spec.get("id_range")
    len_range = spec.get("len_range")
    defined = spec.get("subtables") or {}
    seen = []
    for sid, n, body in subs:
        seen.append(sid)
        if not sid.isdigit():
            problems.append(("sub-table-id", f"sub-table id {sid!r} is not numeric"))
            continue
        if id_range and not (id_range[0] <= int(sid) <= id_range[1]):
            problems.append(("sub-table-id", f"sub-table id {sid} outside {id_range[0]:02d}-{id_range[1]:02d}"))
            continue
        if len_range and not (len_range[0] <= n <= len_range[1]):
            problems.append(("sub-table-length", f"sub-table {sid} length {n} outside {len_range[0]}-{len_range[1]}"))
        d = defined.get(sid)
        if d is None:
            if sid in (spec.get("reserved") or ()):
                problems.append(("reserved-sub-table", f"sub-table {sid} is reserved"))
            elif spec.get("undefined_is_error"):
                problems.append(("undefined-sub-table", f"sub-table {sid} is not defined for this table"))
            continue
        lo, hi = d.get("len", [1, 999])
        if not (lo <= n <= hi):
            problems.append(("sub-table-length", f"sub-table {sid} length {n}, expected {lo}" + (f"-{hi}" if hi != lo else "")))
            continue
        if d.get("charset") and not _check_charset(body, d["charset"]):
            problems.append(("sub-table-charset", f"sub-table {sid} data {body!r} is not {d['charset']}"))
        if content:
            if d.get("values") and body not in d["values"]:
                problems.append(("sub-table-value", f"sub-table {sid} value {body!r} not in {d['values']}"))
            if d.get("pattern") and not re.fullmatch(d["pattern"], body):
                problems.append(("sub-table-value", f"sub-table {sid} value {body!r} invalid"))
    for a, b in spec.get("mutually_exclusive") or ():
        if a in seen and b in seen:
            problems.append(("mutually-exclusive-sub-tables", f"sub-tables {a} and {b} together"))
    return problems


def table_problems(value, spec, kind, network_name=""):
    """List of (pattern, message) for one Variable Information value against an Appendix I layout."""
    content = kind not in FORMAT_ONLY_KINDS
    problems = []
    lo, hi = spec.get("len", [1, 982])
    by_net = spec.get("len_by_network") or {}
    if network_name in by_net:
        lo = hi = by_net[network_name]
    if not (lo <= len(value) <= hi):
        problems.append(("length", f"{len(value)} character(s), expected {lo}" + (f"-{hi}" if hi != lo else "")))
    if not _check_charset(value, spec.get("charset")):
        problems.append(("charset", f"not {spec.get('charset')}"))
    structure = spec.get("structure")
    if structure == "zip_first9" and len(value) >= 9:
        if not re.fullmatch(r"[0-9]{5}([0-9]{4}| {4})", value[:9]):
            problems.append(("zip-structure", "first 9 characters are not ZIP (5 digits + 4 spaces) or ZIP+4 (9 digits)"))
    elif structure == "zip_first9":
        problems.append(("zip-structure", "shorter than the 9-character ZIP/ZIP+4 prefix"))
    if structure == "ddmmccyy" and not valid_ddmmccyy(value):
        problems.append(("date-format", f"{value!r} is not a valid DDMMCCYY date"))
    if structure == "subtables":
        problems.extend(_subtable_problems(value, spec, content))
    if content and spec.get("values") and value not in spec["values"]:
        problems.append(("invalid-code", f"{value!r} not in {spec['values']}"))
    if content and spec.get("positions"):
        for pos in spec["positions"]:
            a, b = pos["from"], pos["to"]
            part = value[a - 1:b]
            if len(value) >= b and part not in pos["values"]:
                problems.append(("invalid-code", f"positions {a}-{b} {part!r} not valid ({pos.get('name', '')})"))
    return problems


def table_check(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    spec = ctx.params
    tid = spec["table_id"]
    for i, it in tables(seg).get(tid) or []:
        raw = it.get(VI)
        value = _text(raw)
        if value == "" or is_placeholder(value):
            continue
        kind = vi_kind(ctx.step, seg_key, i)
        problems = table_problems(value, spec, kind, network(ctx))
        if not problems:
            continue
        patterns = sorted({p for p, _ in problems})
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual=value, expected=spec.get("expected", ""),
                          segment=seg_key, element=SECTION, item_index=i, sub_field=VI,
                          note=f"Table {tid}: " + "; ".join(m for _, m in problems),
                          pattern=f"{tid}:" + "+".join(patterns))


TABLE_RULES = tuple(f"REQ-VI-{n:03d}" for n in range(20, 43))
for _rule_id in TABLE_RULES:
    check(_rule_id)(lambda ctx: table_check(ctx))


# --- REQ-VI-050..053 context rules ------------------------------------------------------------------
@check("REQ-VI-050")
def suspected_fraud_reversal_context(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None or "017" not in tables(seg):
        return
    tt, _ = prompt_code(td)
    p = ctx.params
    if tt in set(p.get("allowed_transaction_types") or ()) or tt in set(p.get("unclear_transaction_types") or ()):
        return
    i, _ = tables(seg)["017"][0]
    yield ctx.finding(pointer=_item_ptr(td, seg_key, i, IND), actual=f"Table 017 with Transaction Type {tt!r}",
                      expected="Table 017 only in a purchase reversal request", segment=seg_key, element=SECTION,
                      item_index=i, sub_field=IND, pattern=f"017-with-transaction-type-{tt or 'blank'}")


@check("REQ-VI-051")
def final_amount_indicator_context(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None or "040" not in tables(seg):
        return
    tt, _ = prompt_code(td)
    reasons = []
    if not is_emv_request(td):
        reasons.append("not-emv")
    if is_follow_on(ctx.step) or tt in set(ctx.params.get("follow_on_transaction_types") or ()):
        reasons.append("not-initial")
    if not reasons:
        return
    i, _ = tables(seg)["040"][0]
    yield ctx.finding(pointer=_item_ptr(td, seg_key, i, IND), actual=f"Table 040 ({td.message_name}, Transaction Type {tt!r})",
                      expected="Table 040 only on an EMV initial transaction", segment=seg_key, element=SECTION,
                      item_index=i, sub_field=IND, pattern="040-" + "+".join(reasons))


@check("REQ-VI-052")
def account_updater_context(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None or "060" not in tables(seg):
        return
    p = ctx.params
    i, it = tables(seg)["060"][0]
    subs, _ = parse_subtables(_text(it.get(VI)), 2, 2)
    ids = [s for s, _, _ in subs]
    if "01" in ids and "02" in ids:
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual=_text(it.get(VI)),
                          expected="sub-table 01 or 02, not both", segment=seg_key, element=SECTION, item_index=i,
                          sub_field=VI, pattern="060-01-and-02")
    tt, _ = prompt_code(td)
    reasons = []
    if tt and tt not in set(p.get("allowed_transaction_types") or ()) and tt not in set(p.get("unclear_transaction_types") or ()):
        reasons.append(f"transaction-type-{tt}")
    entry = pan_entry_mode(seg)
    if entry in set(p.get("card_present_pan_entry_modes") or ()):
        reasons.append(f"card-present-entry-mode-{entry}")
    if reasons:
        yield ctx.finding(pointer=_item_ptr(td, seg_key, i, IND), actual=f"Table 060 with Transaction Type {tt!r}, PAN Entry Mode {entry!r}",
                          expected="Table 060 only on card-not-present Auth, Sale or Refund requests", segment=seg_key,
                          element=SECTION, item_index=i, sub_field=IND, pattern="060-" + "+".join(reasons))


@check("REQ-VI-053")
def recurring_indicator_card_type(ctx):
    td = ctx.step.td
    seg_key, seg = segment_111(td)
    if seg is None:
        return
    p = ctx.params
    for i, it in tables(seg).get("013") or []:
        if _text(it.get(VI)) != "R":
            continue
        _, card_type = prompt_code(td)
        net = network(ctx)
        reasons = []
        if card_type != p.get("card_type", "020"):
            reasons.append(f"card-type-{card_type or 'blank'}")
        if net and net not in set(p.get("networks") or ()):
            reasons.append(f"network-{net}")
        if reasons:
            yield ctx.finding(pointer=_item_ptr(td, seg_key, i, VI), actual=f"R with Card Type {card_type!r}, network {net!r}",
                              expected="R only with Card Type 020 on a Visa, MasterCard, Discover or Amex card",
                              segment=seg_key, element=SECTION, item_index=i, sub_field=VI,
                              pattern="013-R-" + "+".join(reasons))
