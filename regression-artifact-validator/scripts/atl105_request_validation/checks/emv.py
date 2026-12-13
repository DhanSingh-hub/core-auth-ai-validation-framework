"""EMV family checks (REQ-EMV-0NN): EMV Request Data Segment (No. 130), EMV Chip Data and EMV presence rules.

ATL105 2026-5 basis: section 12.20 (Segment 130 layout and separators), section 11.8.1 (EMV Financial
Transaction Request), section 10.14 (EMV processing, fallback), Chapter 13 elements 84, 118, 187-192,
Appendix J (POS entry modes), Appendix R (chip data example) and Appendix T (EMV additional information).

EMV Chip Data (Element 190) is binary after its 2-byte table length; the test data JSON carries it as a
hexadecimal rendering, so its byte count is len(hex) / 2. The TLV parser below follows Element 190 exactly
(1- or 2-byte tags, short/long length forms, values of at most 255 bytes) instead of the generic BER parser
`jsonio.emv_tags`, which accepts tags longer than two bytes and does not locate the failing item.
"""

from ..registry import check

SEG130 = "130"
SEG130_NAME = "EMV Request Data Segment"
SEG111 = "111"
EMV_FTR = "EMV Financial Transaction Request"

F_TYPE, F_LEN = "SegmentType", "SegmentLength"
F_CAPK, F_CSN = "CAPublicKeyFileChecksum", "EMVCardSequenceNumber"
F_CDL, F_CD = "EMVChipDataLength", "EMVChipData"
F_AII, F_AIL, F_AI = ("EMVAdditionalInformationIndicator", "EMVAdditionalInformationLength",
                      "EMVAdditionalInformation")
ADDINFO_FIELDS = (F_AII, F_AIL, F_AI)

ABSENT = "(absent)"
_HEX = frozenset("0123456789abcdefABCDEF")
_FOLLOW_UP_ROLES = frozenset({"completion", "cancellation", "reversal", "timeout_reversal", "void",
                              "void_return", "moto_reversal"})


# --- helpers -----------------------------------------------------------------------------------------------
def seg130(td):
    """(segment_key, segment_dict) of Segment 130, found by Segment Type or by its segment name."""
    key, seg = td.segment(SEG130)
    if seg is None:
        candidate = (td.message or {}).get(SEG130_NAME)
        if isinstance(candidate, dict):
            return SEG130_NAME, candidate
    return key, seg


def text(value):
    return None if value is None else (value if isinstance(value, str) else str(value))


def chip_bytes(value):
    """Bytes of a hex-rendered binary field, or None when the value is not an even-length hex string."""
    if not isinstance(value, str) or len(value) % 2 or any(c not in _HEX for c in value):
        return None
    return bytes.fromhex(value)


def parse_chip(raw: bytes) -> dict:
    """Parse EMV Chip Data per Element 190 / Appendix R.

    Returns {"prefix": hex of the 2-byte table length or None, "items": [(offset, tag, length, value_hex, end)],
    "error": (pattern, offset, tag, detail) or None, "complete": bool}. Parsing stops at the first structural error.
    """
    out = {"prefix": None, "items": [], "error": None, "complete": False}
    if len(raw) < 2:
        out["error"] = ("too-short", 0, None, f"{len(raw)} byte(s); the 2-byte table length is missing")
        return out
    out["prefix"] = raw[:2].hex().upper()
    pos, size = 2, len(raw)
    while pos < size:
        start = pos
        first = raw[pos]
        pos += 1
        if first & 0x1F == 0x1F:  # last five bits all on -> two-byte tag (Element 190, Component Tag)
            if pos >= size:
                out["error"] = ("tag-truncated", start, raw[start:pos].hex().upper(), "second tag byte missing")
                return out
            pos += 1
        tag = raw[start:pos].hex().upper()
        if pos >= size:
            out["error"] = ("length-missing", start, tag, "no length byte after the tag")
            return out
        first_len = raw[pos]
        pos += 1
        if first_len & 0x80:  # first bit on -> next seven bits give the number of length bytes
            count = first_len & 0x7F
            if count == 0 or pos + count > size:
                out["error"] = ("length-invalid", start, tag,
                                f"long-form length announces {count} length byte(s), {size - pos} remain")
                return out
            length = int.from_bytes(raw[pos:pos + count], "big")
            pos += count
        else:
            length = first_len
        if pos + length > size:
            out["error"] = ("value-truncated", start, tag, f"length {length} but only {size - pos} byte(s) remain")
            return out
        out["items"].append((start, tag, length, raw[pos:pos + length].hex().upper(), pos + length))
        pos += length
    out["complete"] = True
    return out


def chip_tags(parsed: dict) -> dict:
    """tag -> value hex; a repeated tag keeps its last value."""
    return {tag: value for _, tag, _, value, _ in parsed["items"]}


def rebuild_chip(raw: bytes, parsed: dict, drop_tags) -> str:
    """Chip data hex without the TLV items whose tag is in drop_tags, with a recomputed BCD table length."""
    body = b"".join(raw[start:end] for start, tag, _, _, end in parsed["items"] if tag not in drop_tags)
    return f"{len(body):04d}" + body.hex().upper()


def is_negative_target(step, seg_key, field) -> bool:
    return step is not None and (seg_key, field) in step.negative_target_elements()


def addinfo_reps(seg: dict) -> list:
    """EMV Additional Information Section repetitions as (list_key, item_index, mapping).

    Flat Indicator/Length/Information fields form one repetition (list_key None); a list of objects holding
    those fields forms one repetition per item.
    """
    reps = []
    if any(f in seg for f in ADDINFO_FIELDS):
        reps.append((None, None, seg))
    for key, value in seg.items():
        if isinstance(value, list):
            for index, item in enumerate(value):
                if isinstance(item, dict) and any(f in item for f in ADDINFO_FIELDS):
                    reps.append((key, index, item))
    return reps


def rep_location(td, seg_key, list_key, index, field) -> dict:
    if list_key is None:
        return {"pointer": td.ptr(seg_key, field), "segment": seg_key, "element": field}
    return {"pointer": td.ptr(seg_key, list_key, index, field), "segment": seg_key, "element": list_key,
            "item_index": index, "sub_field": field}


def field_location(td, seg_key, seg, field) -> dict:
    """Location of a Segment 130 field; an absent field points at the segment object."""
    pointer = td.ptr(seg_key, field) if field in seg else td.ptr(seg_key)
    return {"pointer": pointer, "segment": seg_key, "element": field}


def pos_entry_mode(step):
    """(PAN Entry Mode, source): positions 1-2 of Variable Information table 005, else the TC leg entry code."""
    _, seg = step.td.segment(SEG111)
    items = (seg or {}).get("VariableInformationSection")
    for item in items if isinstance(items, list) else []:
        if isinstance(item, dict) and text(item.get("VariableInformationIndicator")) == "005":
            value = text(item.get("VariableInformation")) or ""
            return (value[:2], "td") if len(value) >= 2 and value[:2].isdigit() else (None, None)
    code = text(step.entry_code)
    return (code[:2], "tc") if code and len(code) >= 2 and code[:2].isdigit() else (None, None)


def step_words(step) -> str:
    return f"{(step.role or '').lower()} {(step.leg_message or '').lower()}"


def is_follow_up(step) -> bool:
    if (step.leg or {}).get("follow_on") is True:
        return True
    words = step_words(step)
    return (step.role or "").lower() in _FOLLOW_UP_ROLES or any(w in words for w in ("reversal", "void", "cancel"))


def segment130_length(seg: dict, nbytes: int, separators: int, width: int) -> int:
    """Element 84 for Segment 130: element lengths (EMV Chip Data in bytes) + Field Separators."""
    total = width
    for field in (F_TYPE, F_CAPK, F_CSN, F_CDL):
        total += len(text(seg.get(field)) or "")
    total += nbytes
    for _, _, rep in addinfo_reps(seg):
        total += sum(len(text(rep.get(f)) or "") for f in ADDINFO_FIELDS)
    return total + separators


# --- Segment 130 Segment Length --------------------------------------------------------------------------
@check("REQ-EMV-001")
def segment_length_value(ctx):
    step = ctx.step
    td = step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    actual = text(seg.get(F_LEN))
    raw = chip_bytes(seg.get(F_CD) if seg.get(F_CD) is not None else "")
    if not actual or not actual.isdigit() or raw is None:
        return
    p = ctx.params
    separators = int(p.get("field_separators", 7))
    width = int(p.get("segment_length_width", 4))
    expected = segment130_length(seg, len(raw), separators, width)
    if int(actual) == expected:
        return
    alternatives = {
        "chip-data-counted-as-hex-characters": expected + len(raw),
        "final-separator-not-counted": expected - 1,
        "separators-not-counted": expected - separators,
    }
    pattern = next((name for name, value in alternatives.items() if value == int(actual)),
                   f"delta={int(actual) - expected:+d}")
    yield ctx.finding(pointer=td.ptr(seg_key, F_LEN), actual=actual, expected=f"{expected:0{width}d}",
                      segment=seg_key, element=F_LEN, corrected=f"{expected:0{width}d}",
                      note=f"elements {expected - separators} (EMV Chip Data {len(raw)} bytes) + {separators} FS",
                      pattern=pattern)


@check("REQ-EMV-002")
def segment_length_format(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    p = ctx.params
    width = int(p.get("segment_length_width", 4))
    maximum = int(p.get("max_segment_length", 3043))
    actual = text(seg.get(F_LEN))
    loc = field_location(td, seg_key, seg, F_LEN)
    expected = f"{width} digits, 0001-{maximum:04d}"
    if not actual:
        yield ctx.finding(actual=ABSENT if actual is None else actual, expected=expected,
                          pattern="absent" if actual is None else "empty", **loc)
    elif not actual.isdigit():
        yield ctx.finding(actual=actual, expected=expected, pattern="non-numeric", **loc)
    elif int(actual) == 0 or int(actual) > maximum:
        yield ctx.finding(actual=actual, expected=expected, pattern=f"out-of-range>{maximum}"
                          if int(actual) > maximum else "zero", **loc)
    elif len(actual) != width:
        yield ctx.finding(actual=actual, expected=expected, corrected=f"{int(actual):0{width}d}",
                          pattern=f"width-{len(actual)}", **loc)


# --- EMV Chip Data Length / EMV Chip Data ---------------------------------------------------------------
@check("REQ-EMV-003")
def chip_data_length(ctx):
    step = ctx.step
    td = step.td
    seg_key, seg = seg130(td)
    if seg is None or is_negative_target(step, seg_key, F_CD):
        return
    data = seg.get(F_CD)
    raw = chip_bytes(data)
    if not data or raw is None or len(raw) > int(ctx.params.get("max_chip_bytes", 999)):
        return  # absent, empty, non-hex or oversized chip data is reported by REQ-EMV-004
    expected = f"{len(raw):03d}"
    actual = text(seg.get(F_CDL))
    if actual == expected:
        return
    if actual is None:
        pattern = "absent"
    elif actual.isdigit() and int(actual) == 2 * len(raw):
        pattern = "counts-hex-characters"
    elif actual.isdigit() and int(actual) == len(raw) - 2:
        pattern = "excludes-table-length"
    elif not (len(actual) == 3 and actual.isdigit()):
        pattern = "format"
    else:
        pattern = "mismatch"
    yield ctx.finding(actual=ABSENT if actual is None else actual, expected=expected, corrected=expected,
                      note=f"EMV Chip Data has {len(data)} hex characters = {len(raw)} bytes", pattern=pattern,
                      **field_location(td, seg_key, seg, F_CDL))


@check("REQ-EMV-004")
def chip_data_present_binary(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    maximum = int(ctx.params.get("max_chip_bytes", 999))
    loc = field_location(td, seg_key, seg, F_CD)
    data = seg.get(F_CD)
    if data is None or data == "":
        yield ctx.finding(actual=ABSENT if data is None else "", expected="EMV Chip Data (required)",
                          pattern="absent" if data is None else "empty", **loc)
        return
    raw = chip_bytes(data)
    if raw is None:
        odd = isinstance(data, str) and len(data) % 2 and all(c in _HEX for c in data)
        yield ctx.finding(actual=data, expected="hex rendering of binary chip data (two hex characters per byte)",
                          pattern="odd-length" if odd else "not-hex", **loc)
    elif len(raw) > maximum:
        yield ctx.finding(actual=data, expected=f"at most {maximum} bytes", note=f"{len(raw)} bytes",
                          pattern=f"over-{maximum}-bytes", **loc)


@check("REQ-EMV-005")
def chip_data_table_length(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    data = seg.get(F_CD)
    raw = chip_bytes(data)
    if not raw:
        return  # absent, empty or non-hex chip data is reported by REQ-EMV-004
    loc = field_location(td, seg_key, seg, F_CD)
    if len(raw) < 2:
        yield ctx.finding(actual=data, expected="2-byte BCD table length followed by TLV data",
                          pattern="too-short", **loc)
        return
    prefix = raw[:2].hex().upper()
    body = len(raw) - 2
    corrected = f"{body:04d}" + data[4:] if body <= 9999 else None
    if not prefix.isdigit():
        yield ctx.finding(actual=data, expected=f"table length {body:04d} (packed BCD)", corrected=corrected,
                          note=f"table length bytes {prefix} are not packed BCD", pattern="table-length-not-bcd",
                          **loc)
    elif int(prefix) != body:
        yield ctx.finding(actual=data, expected=f"table length {body:04d} (bytes after the table length)",
                          corrected=corrected, note=f"table length {prefix} vs {body} following bytes",
                          pattern="table-length-equals-total" if int(prefix) == len(raw) else "table-length-mismatch",
                          **loc)


@check("REQ-EMV-006")
def chip_data_tlv(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    raw = chip_bytes(seg.get(F_CD))
    if not raw or len(raw) < 2:
        return
    data = seg.get(F_CD)
    loc = field_location(td, seg_key, seg, F_CD)
    max_value = int(ctx.params.get("max_value_bytes", 255))
    parsed = parse_chip(raw)
    if parsed["error"]:
        pattern, offset, tag, detail = parsed["error"]
        yield ctx.finding(actual=data, expected="complete Tag/Length/Value items up to the end of EMV Chip Data",
                          note=f"byte {offset} tag {tag}: {detail}", pattern=pattern, **loc)
    for offset, tag, length, _, _ in parsed["items"]:
        if length > max_value:
            yield ctx.finding(actual=data, expected=f"TLV values of at most {max_value} bytes",
                              note=f"byte {offset} tag {tag}: value of {length} bytes",
                              pattern=f"value-over-{max_value}", **loc)


@check("REQ-EMV-019")
def chip_data_duplicate_tags(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    raw = chip_bytes(seg.get(F_CD))
    if not raw or len(raw) < 2:
        return
    seen = {}
    for offset, tag, _, _, _ in parse_chip(raw)["items"]:
        seen.setdefault(tag, []).append(offset)
    for tag, offsets in seen.items():
        if len(offsets) > 1:
            yield ctx.finding(actual=seg.get(F_CD), expected="each tag once, holding the last value of that data element",
                              note=f"tag {tag} appears {len(offsets)} times at bytes {offsets}",
                              pattern="duplicate-tag", **field_location(td, seg_key, seg, F_CD))


@check("REQ-EMV-007")
def chip_data_forbidden_tags(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    raw = chip_bytes(seg.get(F_CD))
    if not raw or len(raw) < 2:
        return
    forbidden = [str(t).upper() for t in ctx.params.get("forbidden_tags", ["5A", "57"])]
    parsed = parse_chip(raw)
    present = [t for t in forbidden if any(tag == t for _, tag, _, _, _ in parsed["items"])]
    if not present:
        return
    corrected = rebuild_chip(raw, parsed, set(present)) if parsed["complete"] else None
    yield ctx.finding(actual=seg.get(F_CD), expected=f"no tag {' / '.join(forbidden)} in EMV Chip Data",
                      corrected=corrected, note="forbidden tag(s): " + ", ".join(present),
                      pattern="tag-" + "-".join(present), **field_location(td, seg_key, seg, F_CD))


@check("REQ-EMV-008")
def chip_data_application_id(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    raw = chip_bytes(seg.get(F_CD))
    if not raw or len(raw) < 2:
        return
    parsed = parse_chip(raw)
    if not parsed["complete"]:
        return  # a truncated TLV stream is reported by REQ-EMV-006
    wanted = [str(t).upper() for t in ctx.params.get("any_of_tags", ["9F06", "84"])]
    tags = chip_tags(parsed)
    if any(t in tags for t in wanted):
        return
    yield ctx.finding(actual=seg.get(F_CD), expected=f"tag {' or '.join(wanted)} present",
                      note="tags present: " + ",".join(tags), pattern="no-aid-tag",
                      **field_location(td, seg_key, seg, F_CD))


# --- EMV Card Sequence Number ---------------------------------------------------------------------------
@check("REQ-EMV-009")
def card_sequence_format(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    value = text(seg.get(F_CSN))
    if not value or value == "   ":
        return  # unpopulated values are judged against tag 5F34 by REQ-EMV-010
    if len(value) == 3 and value.isdigit() and int(value) <= 99:
        return
    if value.isdigit() and int(value) <= 99:
        corrected, pattern = f"{int(value):03d}", f"width-{len(value)}"
    elif value.isdigit():
        corrected, pattern = None, "out-of-range"
    else:
        corrected, pattern = None, "charset"
    yield ctx.finding(actual=value, expected="000-099 (3 digits) or three spaces", corrected=corrected,
                      pattern=pattern, **field_location(td, seg_key, seg, F_CSN))


@check("REQ-EMV-010")
def card_sequence_vs_5f34(ctx):
    step = ctx.step
    td = step.td
    seg_key, seg = seg130(td)
    if seg is None or is_negative_target(step, seg_key, F_CD):
        return
    raw = chip_bytes(seg.get(F_CD))
    if not raw or len(raw) < 2:
        return
    parsed = parse_chip(raw)
    if not parsed["complete"]:
        return
    tags = chip_tags(parsed)
    value = text(seg.get(F_CSN))
    if "5F34" in tags:
        tag_value = tags["5F34"]
        if not tag_value.isdigit() or int(tag_value) > 99:
            return  # tag 5F34 content is not a 000-099 sequence number; nothing to compare
        expected, pattern = f"{int(tag_value):03d}", "differs-from-5F34"
        note = f"tag 5F34 = {tag_value}"
    else:
        expected, pattern = "   ", "not-space-filled-without-5F34"
        note = "tag 5F34 not in EMV Chip Data"
    if value == expected:
        return
    if value is None or value == "":
        pattern = "absent" if value is None else "empty"
    yield ctx.finding(actual=ABSENT if value is None else value, expected=expected, corrected=expected, note=note,
                      pattern=pattern, **field_location(td, seg_key, seg, F_CSN))


# --- EMV Additional Information Section ----------------------------------------------------------------
@check("REQ-EMV-011")
def additional_information_values(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    p = ctx.params
    indicators = [str(x) for x in p.get("request_indicators", ["001"])]
    table_values = [str(x) for x in p.get("emv_table_data_values", ["EMVYES", "EMVNOT"])]
    reps = addinfo_reps(seg)
    if not reps:
        yield ctx.finding(pointer=td.ptr(seg_key), actual=ABSENT, expected="EMV Additional Information Section "
                          "(Indicator, Length, Information)", segment=seg_key, element=F_AII,
                          pattern="section-absent")
        return
    for list_key, index, rep in reps:
        indicator = text(rep.get(F_AII))
        if indicator not in indicators:
            pattern = "indicator-absent" if indicator is None else (
                "indicator-empty" if indicator == "" else "indicator-not-allowed")
            yield ctx.finding(actual=ABSENT if indicator is None else indicator,
                              expected=" or ".join(indicators), pattern=pattern,
                              **rep_location(td, seg_key, list_key, index, F_AII))
            continue
        if indicator != "001":
            continue  # only EMV Table Data (001) has request values defined in Appendix T
        info = text(rep.get(F_AI))
        if info not in table_values:
            yield ctx.finding(actual=ABSENT if info is None else info, expected=" or ".join(table_values),
                              pattern="table-data-not-allowed" if info else ("absent" if info is None else "empty"),
                              **rep_location(td, seg_key, list_key, index, F_AI))


@check("REQ-EMV-012")
def additional_information_length(ctx):
    step = ctx.step
    td = step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    maximum = int(ctx.params.get("max_length", 985))
    for list_key, index, rep in addinfo_reps(seg):
        if is_negative_target(step, seg_key, F_AI):
            continue
        info = text(rep.get(F_AI))
        if not info or len(info) > maximum:
            continue  # absent/empty information is reported by REQ-EMV-011
        expected = f"{len(info):03d}"
        actual = text(rep.get(F_AIL))
        if actual == expected:
            continue
        if actual is None or actual == "":
            pattern = "absent" if actual is None else "empty"
        elif not (len(actual) == 3 and actual.isdigit()):
            pattern = "format"
        else:
            pattern = "mismatch"
        yield ctx.finding(actual=ABSENT if actual is None else actual, expected=expected, corrected=expected,
                          note=f"EMV Additional Information has {len(info)} characters", pattern=pattern,
                          **rep_location(td, seg_key, list_key, index, F_AIL))


# --- CA Public Key File Checksum -------------------------------------------------------------------------
@check("REQ-EMV-013")
def capk_checksum_format(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    value = text(seg.get(F_CAPK))
    width = int(ctx.params.get("length", 25))
    if not value or (len(value) == width and value.isdigit()):
        return
    pattern = "non-numeric" if not value.isdigit() else f"length-{len(value)}"
    yield ctx.finding(actual=value, expected=f"{width} numeric digits", pattern=pattern,
                      **field_location(td, seg_key, seg, F_CAPK))


@check("REQ-EMV-014")
def capk_checksum_presence(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    value = text(seg.get(F_CAPK))
    if value:
        return
    yield ctx.finding(actual=ABSENT if value is None else "", expected="25-digit CA Public Key File Checksum",
                      pattern="absent" if value is None else "empty", **field_location(td, seg_key, seg, F_CAPK))


# --- Segment 130 presence --------------------------------------------------------------------------------
@check("REQ-EMV-015")
def emv_request_has_segment_130(ctx):
    step = ctx.step
    td = step.td
    if td.message_name != EMV_FTR or seg130(td)[1] is not None:
        return
    exempt = [str(w).lower() for w in ctx.params.get("exempt_step_keywords", ["reversal", "void", "cancel"])]
    if any(w in step_words(step) for w in exempt):
        return
    yield ctx.finding(pointer=td.ptr(), actual=ABSENT, expected="EMV Request Data Segment (No. 130)",
                      segment=SEG130_NAME, element=None, note=f"segments sent: {td.segment_types()}",
                      pattern="segment-130-missing")


@check("REQ-EMV-016")
def segment_130_only_in_emv_request(ctx):
    td = ctx.step.td
    seg_key, seg = seg130(td)
    if seg is None or td.message_name == EMV_FTR:
        return
    yield ctx.finding(pointer=td.ptr(seg_key), actual=f"Segment 130 in {td.message_name}",
                      expected=f"Segment 130 only in an {EMV_FTR}", segment=seg_key, element=None,
                      pattern="segment-130-outside-emv-request")


@check("REQ-EMV-017")
def chip_entry_requires_segment_130(ctx):
    step = ctx.step
    td = step.td
    if td.message_name == EMV_FTR or seg130(td)[1] is not None or is_follow_up(step):
        return
    mode, source = pos_entry_mode(step)
    chip_modes = [str(m) for m in ctx.params.get("chip_read_entry_modes", ["05", "07"])]
    if mode not in chip_modes:
        return
    yield ctx.finding(pointer=td.ptr(), actual=f"{td.message_name} without Segment 130, POS Entry Mode {mode}",
                      expected=f"{EMV_FTR} with EMV Request Data Segment (No. 130)", segment=SEG130_NAME,
                      element=None, note=f"PAN Entry Mode {mode} from {_mode_source(source)}",
                      pattern=f"entry-mode-{mode}-without-segment-130")


@check("REQ-EMV-018")
def segment_130_not_with_non_chip_entry(ctx):
    step = ctx.step
    td = step.td
    seg_key, seg = seg130(td)
    if seg is None:
        return
    mode, source = pos_entry_mode(step)
    modes = [str(m) for m in ctx.params.get("non_chip_entry_modes", ["79", "80", "90"])]
    if mode not in modes:
        return
    yield ctx.finding(pointer=td.ptr(seg_key), actual=f"Segment 130 with POS Entry Mode {mode}",
                      expected="no EMV chip data on a fallback or magnetic-stripe request", segment=seg_key,
                      element=None, note=f"PAN Entry Mode {mode} from {_mode_source(source)}",
                      pattern=f"segment-130-with-entry-mode-{mode}")


def _mode_source(source) -> str:
    return "Variable Information table 005" if source == "td" else "TC leg entry_code"
