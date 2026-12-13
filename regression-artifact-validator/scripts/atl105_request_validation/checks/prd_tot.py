"""PRD (Product Code Data Segment No. 102) and TOT (Totals Request / Totals Data Segment No. 105) checks.

Every check judges the JSON request exactly as it is (no wire encoding). Field Separators and Product Data
Field Delimiters do not exist in the JSON; Segment Length checks add one byte for each separator that
ATL105 2026-5 places in the segment.
"""

import datetime
import re

from ..model import RUNTIME_CANCELLED
from ..registry import check

SEG102_NAME = "Product Code Data Segment"
SEG157_NAME = "Adjusted Product Code Data Segment"
SEG105_NAME = "Totals Data Segment"
SEG100_NAME = "Standard Message Data Segment"

PRODUCT_FIELDS = ("ProductCode", "UnitofMeasure", "Quantity", "UnitPrice", "ProductAmount")
CATEGORY_FIELDS = ("CardLabel", "CardTypeTotalCount", "CardTypeTotalAmount")
TOTALS_FIELDS_1_14 = ("SegmentType", "SegmentLength", "InformationByte", "TerminalIdentifier", "PromptCode",
                      "EmployeeNumber", "Password", "TotalsDate", "HardwareVersion", "SoftwareVersion",
                      "FirmwareVersion", "SequenceNumber", "CurrencyCode", "GrandTotal")
AMOUNT_FIELDS_100 = ("FuelPurchaseAmount", "NonfuelAmount", "TaxAmount", "CashAmount")

DEFAULT_SERVICE_LEVELS = ("F", "S", "N", "X", "H", "O")
DEFAULT_UNITS_OF_MEASURE = ("C", "G", "H", "I", "K", "L", "M", "P", "Q", "U", "W", "Z", "O")
DEFAULT_FUEL_CODE_RANGES = ((1, 99), (150, 174), (225, 249), (300, 399))
DEFAULT_NEGATIVE_CODE_RANGES = ((900, 949),)
DEFAULT_UNCLASSIFIED_CODE_RANGES = ((600, 624), (807, 809))
DEFAULT_CARD_LABELS = ("CC", "TE", "DS", "AO", "DB", "FL", "CS", "PR", "CK", "EF", "EC", "SV1", "SV2", "SV3",
                       "SV4", "ECA", "EWIC", "EK")
DEFAULT_GRAND_TOTAL_EXCLUDED_LABELS = ("AO", "SV1", "SV3", "SV4", "HD")
DEFAULT_TOTALS_DATE_CODES = ("111111", "222222", "333333", "444444", "555555", "999999")

_FLAT_KEY = re.compile(r"^(?P<base>[A-Za-z]+?)(?:[ _-]?\[?(?P<n>\d+)\]?)?$")
_ALNUM = re.compile(r"^[A-Za-z0-9]+$")
_ALNUM_PADDED = re.compile(r"^[A-Za-z0-9]+ *$")


# --- small helpers -------------------------------------------------------------------------------------
def _text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, dict):
        return "".join(_text(v) for v in value.values())
    if isinstance(value, list):
        return "".join(_text(v) for v in value)
    return str(value)


def _segment(td, seg_type, name):
    key, seg = td.segment(seg_type)
    if seg is None:
        msg = td.message or {}
        if isinstance(msg.get(name), dict):
            return name, msg[name]
    return key, seg


def _ranges(params, key, default):
    return tuple(tuple(r) for r in params.get(key, default))


def _in_ranges(code: int, ranges) -> bool:
    return any(lo <= code <= hi for lo, hi in ranges)


def _groups(seg: dict, fields: tuple) -> list:
    """Repeated field groups (products or category totals) in file order.

    Layouts: a list of objects holding the fields (like VariableInformationSection), or flat keys with an
    optional numeric suffix ('ProductCode', 'ProductCode2', 'ProductCode_2', 'ProductCode[2]').
    Each group: {"index", "values": {field: text}, "present": {fields}, "where": {field: (parts, element,
    item_index, sub_field)}} where `where` feeds pointers and the engine's value-kind lookup.
    """
    groups = []
    for key, value in seg.items():
        if isinstance(value, list) and any(isinstance(it, dict) and set(it) & set(fields) for it in value):
            for i, item in enumerate(value):
                if not isinstance(item, dict):
                    continue
                groups.append({"values": {f: _text(item.get(f)) for f in fields},
                               "present": {f for f in fields if f in item},
                               "where": {f: ((key, i, f), key, i, f) for f in fields}})
    flat = {}
    for key in seg:
        match = _FLAT_KEY.match(key)
        if match and match.group("base") in fields and not isinstance(seg[key], (dict, list)):
            flat.setdefault(int(match.group("n") or 1), {})[match.group("base")] = key
    for n in sorted(flat):
        keys = flat[n]
        groups.append({"values": {f: _text(seg.get(keys[f])) if f in keys else "" for f in fields},
                       "present": set(keys),
                       "where": {f: ((keys.get(f, f),), f, (n - 1) or None, None) for f in fields}})
    for i, group in enumerate(groups):
        group["index"] = i
    return groups


def _loc(td, seg_key, where) -> dict:
    parts, element, item_index, sub_field = where
    return {"pointer": td.ptr(seg_key, *parts), "segment": seg_key, "element": element,
            "item_index": item_index, "sub_field": sub_field}


def _field_where(field):
    return ((field,), field, None, None)


def _kind(step, seg_key, where) -> str:
    _, element, item_index, sub_field = where
    return step.value_kind(seg_key, element, item_index, sub_field)


def _allowed_kinds(ctx):
    kinds = (ctx.rule.get("applies_to") or {}).get("value_kinds")
    return None if not kinds or "*" in kinds else set(kinds)


def _pick_location(ctx, candidates):
    """Point at the first involved field whose value kind the rule does not judge (the engine then suppresses
    the finding with that reason); otherwise at the first candidate."""
    allowed = _allowed_kinds(ctx)
    for seg_key, where in candidates:
        kind = _kind(ctx.step, seg_key, where)
        if kind == "negative_target" or (allowed is not None and kind not in allowed):
            return seg_key, where
    return candidates[0]


_RUNTIME_FLAG = re.compile(r"FLOW_LINK_NEEDS_RUNTIME_VALUE: '([^']+)' comes from step (\d+)'s RESPONSE")
_INDEX_SUFFIX = re.compile(r"\s*\[\d+\]$")


def _runtime_source(step, seg_key, where):
    """Response value a runtime-linked field is filled from, as declared by the test case: the step's
    runtime_substitutions entry for the element, or its FLOW_LINK_NEEDS_RUNTIME_VALUE flag. None when undeclared."""
    _, element, item_index, sub_field = where
    name, entry = step.element(seg_key, element, item_index, sub_field)
    if entry is None:
        return None
    base = _INDEX_SUFFIX.sub("", name or "")
    for sub in (step.raw or {}).get("runtime_substitutions") or []:
        if sub.get("element") == base and str(sub.get("from_step", "")).isdigit():
            return base, int(sub["from_step"])
    for flag in entry.get("flags") or []:
        match = _RUNTIME_FLAG.match(str(flag))
        if match:
            return match.group(1), int(match.group(2))
    return None


def _runtime_independent_delta(ctx, left, right):
    """Proof that `sum(left) == sum(right)` fails whatever the runtime-linked values turn out to be.

    left/right: [(seg_key, where, sign, delivered value)]. Every runtime-linked term must declare its response source,
    the terms of one source must carry the same provisional value and cancel out across the two sides, and every other
    term must be a value kind the rule judges. Returns the delta of the remaining terms, or None when not provable."""
    allowed = _allowed_kinds(ctx)
    coefficient, values, delta, runtime = {}, {}, 0, False
    for side, terms in ((1, left), (-1, right)):
        for seg_key, where, sign, value in terms:
            kind = _kind(ctx.step, seg_key, where)
            if kind == "runtime_link":
                source = _runtime_source(ctx.step, seg_key, where)
                if source is None:
                    return None
                runtime = True
                coefficient[source] = coefficient.get(source, 0) + side * sign
                values.setdefault(source, set()).add(value)
            elif kind != "negative_target" and (allowed is None or kind in allowed):
                delta += side * sign * value
            else:
                return None
    if not runtime or any(coefficient.values()) or any(len(v) != 1 for v in values.values()):
        return None
    return delta or None


def _code_int(value: str):
    return int(value) if len(value) == 3 and value.isdigit() else None


def _amount(value: str):
    """Implied-decimal amount as an integer number of minor units; '' -> 0; None when not numeric."""
    if value == "":
        return 0
    return int(value) if value.isdigit() else None


def _implied_decimal_problem(value: str, max_len: int, max_decimals: int):
    if value == "":
        return "required field not populated", "empty"
    if not value.isdigit():
        return "not numeric", "non-numeric"
    if len(value) > max_len:
        return f"longer than {max_len} digits", "too-long"
    decimals = int(value[0])
    if decimals > max_decimals:
        return f"leading digit {decimals} exceeds the maximum of {max_decimals} assumed decimal places", \
            "decimals>max"
    if len(value) - 1 < max(1, decimals):
        return (f"leading digit {decimals} needs at least {max(1, decimals)} digit(s) after it "
                f"(a digit for every assumed decimal position)"), "missing-decimal-digits"
    return None, None


def _one_code_problem(value: str, valid, field_label: str):
    if value == "":
        return f"{field_label} is required but not populated", "empty"
    if len(value) != 1:
        return f"{field_label} must be exactly one character", "length"
    if value in valid:
        return None, None
    if value.isdigit():
        return None, None  # 0-9 are reserved for private use
    return f"{field_label} '{value}' is not a defined code (other values are reserved for future use)", "undefined-code"


def _valid_mmddyy(value: str) -> bool:
    try:
        datetime.date(2000 + int(value[4:6]), int(value[0:2]), int(value[2:4]))
    except ValueError:
        return False
    return True


# --- PRD: Product Code Data Segment (No. 102) -----------------------------------------------------------
def _seg102(ctx):
    td = ctx.step.td
    seg_key, seg = _segment(td, "102", SEG102_NAME)
    return td, seg_key, seg


@check("REQ-PRD-001")
def prd_segment_length(ctx):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    products = _groups(seg, PRODUCT_FIELDS)
    expected = 3 + 1 + 3 + 1 + len(_text(seg.get("ServiceLevel"))) + len(_text(seg.get("NumberofProducts")))
    for group in products:
        v = group["values"]
        expected += (len(v["ProductCode"]) + len(v["UnitofMeasure"]) + len(v["Quantity"]) + 1
                     + len(v["UnitPrice"]) + 1 + len(v["ProductAmount"]) + 1)
    actual = _text(seg.get("SegmentLength")) if "SegmentLength" in seg else None
    wanted = f"{expected:03d}"
    if actual == wanted:
        return
    if actual is not None and actual.isdigit():
        pattern = f"delta={int(actual) - expected:+d}" if int(actual) != expected else "not-3-digits"
    else:
        pattern = "absent" if actual is None else "non-numeric"
    yield ctx.finding(pointer=td.ptr(seg_key, "SegmentLength"), actual=actual if actual is not None else "(absent)",
                      expected=wanted, corrected=wanted, segment=seg_key, element="SegmentLength",
                      note=f"8 bytes for Segment Type/Segment Length and their Field Separators + Service Level + "
                           f"Number of Products + {len(products)} product(s) with 3 delimiters each = {expected}",
                      pattern=pattern)


@check("REQ-PRD-002")
def prd_number_of_products(ctx):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    products = _groups(seg, PRODUCT_FIELDS)
    count = len(products)
    max_products = int(ctx.params.get("max_products", 10))
    actual = _text(seg.get("NumberofProducts")) if "NumberofProducts" in seg else None
    shown = actual if actual is not None else "(absent)"
    where = dict(pointer=td.ptr(seg_key, "NumberofProducts"), segment=seg_key, element="NumberofProducts")
    if count == 0:
        yield ctx.finding(actual=shown, expected="01-10 product entries in the segment", **where,
                          note="no product entries", pattern="no-products")
        return
    if count > max_products:
        yield ctx.finding(actual=shown, expected=f"at most {max_products:02d} products", **where,
                          note=f"{count} product entries", pattern="more-than-max")
        return
    wanted = f"{count:02d}"
    if actual != wanted:
        pattern = "count-mismatch" if actual and actual.isdigit() and int(actual) != count else "format"
        yield ctx.finding(actual=shown, expected=wanted, corrected=wanted, **where,
                          note=f"{count} product entries in the segment", pattern=pattern)


@check("REQ-PRD-003")
def prd_service_level_and_unit_of_measure(ctx):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    levels = tuple(ctx.params.get("service_levels", DEFAULT_SERVICE_LEVELS))
    units = tuple(ctx.params.get("units_of_measure", DEFAULT_UNITS_OF_MEASURE))
    value = _text(seg.get("ServiceLevel"))
    problem, pattern = _one_code_problem(value, levels, "Service Level")
    if problem:
        yield ctx.finding(pointer=td.ptr(seg_key, "ServiceLevel"), actual=value if "ServiceLevel" in seg else "(absent)",
                          expected="one of " + "/".join(levels) + " (0-9 private use)", segment=seg_key,
                          element="ServiceLevel", note=problem, pattern="service-level-" + pattern)
    for group in _groups(seg, PRODUCT_FIELDS):
        value = group["values"]["UnitofMeasure"]
        problem, pattern = _one_code_problem(value, units, "Unit of Measure")
        if problem:
            yield ctx.finding(actual=value if "UnitofMeasure" in group["present"] else "(absent)",
                              expected="one of " + "/".join(units) + " (0-9 private use)",
                              note=f"product {group['index'] + 1}: {problem}", pattern="unit-of-measure-" + pattern,
                              **_loc(td, seg_key, group["where"]["UnitofMeasure"]))


@check("REQ-PRD-004")
def prd_product_code(ctx):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    unused = set(ctx.params.get("unused_codes", ["000"]))
    for group in _groups(seg, PRODUCT_FIELDS):
        value = group["values"]["ProductCode"]
        if len(value) == 3 and value.isdigit() and value not in unused:
            continue
        if value == "":
            note, pattern = "required field not populated", "empty"
        elif value in unused:
            note, pattern = f"Product Code {value} is marked 'Not used' in Appendix F", "unused-code"
        else:
            note, pattern = "not a three-digit code", "format"
        yield ctx.finding(actual=value if "ProductCode" in group["present"] else "(absent)",
                          expected="three-digit Appendix F code 001-999", note=f"product {group['index'] + 1}: {note}",
                          pattern=pattern, **_loc(td, seg_key, group["where"]["ProductCode"]))


def _implied_decimal_check(ctx, field, label):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    max_len = int(ctx.params.get("max_length", 9))
    max_decimals = int(ctx.params.get("max_decimals", 3))
    for group in _groups(seg, PRODUCT_FIELDS):
        value = group["values"][field]
        problem, pattern = _implied_decimal_problem(value, max_len, max_decimals)
        if problem:
            yield ctx.finding(actual=value if field in group["present"] else "(absent)",
                              expected=f"leading digit 0-{max_decimals} (= assumed decimal places), then at least one "
                                       f"digit per decimal place; at most {max_len} digits",
                              note=f"product {group['index'] + 1} {label}: {problem}", pattern=pattern,
                              **_loc(td, seg_key, group["where"][field]))


@check("REQ-PRD-005")
def prd_quantity_format(ctx):
    yield from _implied_decimal_check(ctx, "Quantity", "Quantity")


@check("REQ-PRD-006")
def prd_unit_price_format(ctx):
    yield from _implied_decimal_check(ctx, "UnitPrice", "Unit Price")


@check("REQ-PRD-007")
def prd_product_amount_format(ctx):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    max_len = int(ctx.params.get("max_length", 12))
    for group in _groups(seg, PRODUCT_FIELDS):
        value = group["values"]["ProductAmount"]
        if value.isdigit() and len(value) <= max_len and int(value) >= 1:
            continue
        if value == "":
            note, pattern = "required field not populated", "empty"
        elif not value.isdigit():
            note, pattern = "not numeric", "non-numeric"
        elif len(value) > max_len:
            note, pattern = f"longer than {max_len} digits", "too-long"
        else:
            note, pattern = "zero amount (valid values start at 1)", "zero"
        yield ctx.finding(actual=value if "ProductAmount" in group["present"] else "(absent)",
                          expected=f"1-{'9' * max_len} (two assumed decimal places)",
                          note=f"product {group['index'] + 1}: {note}", pattern=pattern,
                          **_loc(td, seg_key, group["where"]["ProductAmount"]))


def _product_codes(products):
    return [_code_int(g["values"]["ProductCode"]) for g in products]


@check("REQ-PRD-008")
def prd_product_total_equals_segment_100_amounts(ctx):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    k100, s100 = _segment(td, "100", SEG100_NAME)
    products = _groups(seg, PRODUCT_FIELDS)
    if s100 is None or not products:
        return
    negative = _ranges(ctx.params, "negative_code_ranges", DEFAULT_NEGATIVE_CODE_RANGES)
    unsigned = _ranges(ctx.params, "unclassified_code_ranges", DEFAULT_UNCLASSIFIED_CODE_RANGES)
    codes = _product_codes(products)
    amounts = [_amount(g["values"]["ProductAmount"]) for g in products]
    seg100 = {f: _amount(_text(s100.get(f))) for f in AMOUNT_FIELDS_100}
    if None in codes or None in amounts or None in seg100.values():
        return  # format defects are reported by the format rules
    if any(_in_ranges(c, unsigned) for c in codes):
        return  # sign of these codes is not stated in 2026-5
    signed = sum(-a if _in_ranges(c, negative) else a for c, a in zip(codes, amounts))
    expected = sum(seg100.values())
    if signed == expected:
        return
    candidates = [(seg_key, g["where"]["ProductAmount"]) for g in products]
    candidates += [(k100, _field_where(f)) for f in AMOUNT_FIELDS_100]
    at_seg, at_where = _pick_location(ctx, candidates)
    parts = " + ".join(f"{f}={_text(s100.get(f)) or '(empty)'}" for f in AMOUNT_FIELDS_100)
    note = f"sum of product amounts {signed} vs Segment 100 {parts} = {expected}"
    pattern, kind = f"delta={signed - expected:+d}", None
    if _kind(ctx.step, at_seg, at_where) == "runtime_link":
        left = [(seg_key, g["where"]["ProductAmount"], -1 if _in_ranges(c, negative) else 1, a)
                for g, c, a in zip(products, codes, amounts)]
        right = [(k100, _field_where(f), 1, seg100[f]) for f in AMOUNT_FIELDS_100]
        delta = _runtime_independent_delta(ctx, left, right)
        if delta is not None:
            at_seg, at_where = candidates[0]
            pattern, kind = f"delta={delta:+d};runtime-values-cancel", RUNTIME_CANCELLED
            note += (f"; the runtime-linked amounts are filled from the same response value on both sides and cancel out, "
                     f"so the request is off by {delta:+d} whatever that value is")
    yield ctx.finding(actual=str(signed), expected=str(expected), **_loc(td, at_seg, at_where), note=note, pattern=pattern,
                      value_kind=kind)


@check("REQ-PRD-009")
def prd_fuel_products_equal_fuel_purchase_amount(ctx):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    k100, s100 = _segment(td, "100", SEG100_NAME)
    products = _groups(seg, PRODUCT_FIELDS)
    if s100 is None or not products:
        return
    fuel = _ranges(ctx.params, "fuel_code_ranges", DEFAULT_FUEL_CODE_RANGES)
    negative = _ranges(ctx.params, "negative_code_ranges", DEFAULT_NEGATIVE_CODE_RANGES)
    unsigned = _ranges(ctx.params, "unclassified_code_ranges", DEFAULT_UNCLASSIFIED_CODE_RANGES)
    codes = _product_codes(products)
    amounts = [_amount(g["values"]["ProductAmount"]) for g in products]
    fuel_amount = _amount(_text(s100.get("FuelPurchaseAmount")))
    if None in codes or None in amounts or fuel_amount is None:
        return
    if any(_in_ranges(c, negative) or _in_ranges(c, unsigned) for c in codes):
        return  # discounts/coupons and unclassified codes change the relation; not judged
    fuel_groups = [g for g, c in zip(products, codes) if _in_ranges(c, fuel)]
    fuel_sum = sum(a for a, c in zip(amounts, codes) if _in_ranges(c, fuel))
    if fuel_sum == fuel_amount:
        return
    fpa_where = (k100, _field_where("FuelPurchaseAmount"))
    if fuel_groups:
        candidates = [(seg_key, g["where"]["ProductAmount"]) for g in fuel_groups] + [fpa_where]
    else:
        candidates = [fpa_where]
    at_seg, at_where = _pick_location(ctx, candidates)
    total = sum(_amount(_text(s100.get(f))) or 0 for f in AMOUNT_FIELDS_100)
    if not fuel_groups:
        pattern = "fuel-amount-without-fuel-product"
    elif fuel_sum == total and fuel_amount < fuel_sum:
        pattern = "fuel-line-carries-whole-sale"
    else:
        pattern = "fuel-sum-mismatch"
    fuel_codes = ",".join(g["values"]["ProductCode"] for g in fuel_groups) or "none"
    yield ctx.finding(actual=str(fuel_sum), expected=_text(s100.get("FuelPurchaseAmount")) or "0",
                      **_loc(td, at_seg, at_where),
                      note=f"fuel product codes {fuel_codes} total {fuel_sum}; Segment 100 Fuel Purchase Amount "
                           f"{_text(s100.get('FuelPurchaseAmount')) or '(empty)'}; Segment 100 total {total}",
                      pattern=pattern)


@check("REQ-PRD-010")
def prd_fuel_products_first(ctx):
    td, seg_key, seg = _seg102(ctx)
    if seg is None:
        return
    fuel = _ranges(ctx.params, "fuel_code_ranges", DEFAULT_FUEL_CODE_RANGES)
    unsigned = _ranges(ctx.params, "unclassified_code_ranges", DEFAULT_UNCLASSIFIED_CODE_RANGES)
    products = _groups(seg, PRODUCT_FIELDS)
    codes = _product_codes(products)
    if None in codes or any(_in_ranges(c, unsigned) for c in codes):
        return
    first_nonfuel = None
    for group, code in zip(products, codes):
        if not _in_ranges(code, fuel):
            if first_nonfuel is None:
                first_nonfuel = group
            continue
        if first_nonfuel is not None:
            yield ctx.finding(actual=f"product {group['index'] + 1} = fuel code {group['values']['ProductCode']}",
                              expected="all fuel product codes before any non-fuel product code",
                              note=f"non-fuel code {first_nonfuel['values']['ProductCode']} at position "
                                   f"{first_nonfuel['index'] + 1} precedes this fuel product",
                              pattern="fuel-after-nonfuel", **_loc(td, seg_key, group["where"]["ProductCode"]))
            return


@check("REQ-PRD-011")
def prd_not_with_segment_157(ctx):
    td = ctx.step.td
    k102, s102 = _segment(td, "102", SEG102_NAME)
    k157, s157 = _segment(td, "157", SEG157_NAME)
    if s102 is None or s157 is None:
        return
    order = [k for k, _ in td.segments()]
    later = k157 if order.index(k157) > order.index(k102) else k102
    yield ctx.finding(pointer=td.ptr(later), actual="Segments 102 and 157 both present",
                      expected="Segment 102 or Segment 157, never both", segment=later, element=None,
                      note="mutually exclusive segments", pattern="102-and-157")


# --- TOT: Totals Request / Totals Data Segment (No. 105) --------------------------------------------
def _seg105(ctx):
    td = ctx.step.td
    seg_key, seg = _segment(td, "105", SEG105_NAME)
    return td, seg_key, seg


@check("REQ-TOT-001")
def tot_segment_length(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    categories = _groups(seg, CATEGORY_FIELDS)
    fixed = sum(3 if f == "SegmentLength" else len(_text(seg.get(f))) for f in TOTALS_FIELDS_1_14) + 14
    cats = sum(len(g["values"][f]) for g in categories for f in CATEGORY_FIELDS)
    expected = fixed + cats
    actual = _text(seg.get("SegmentLength")) if "SegmentLength" in seg else None
    wanted = f"{expected:03d}"
    if actual == wanted:
        return
    if actual is not None and actual.isdigit():
        pattern = f"delta={int(actual) - expected:+d}" if int(actual) != expected else "not-3-digits"
    else:
        pattern = "absent" if actual is None else "non-numeric"
    yield ctx.finding(pointer=td.ptr(seg_key, "SegmentLength"), actual=actual if actual is not None else "(absent)",
                      expected=wanted, corrected=wanted, segment=seg_key, element="SegmentLength",
                      note=f"Fields 1-14 {fixed - 14} bytes + 14 Field Separators + {len(categories)} category "
                           f"total(s) {cats} bytes without separators = {expected}", pattern=pattern)


@check("REQ-TOT-002")
def tot_message_composition(ctx):
    td = ctx.step.td
    if td.message_name != "Totals Request":
        return
    seg_key, seg = _segment(td, "105", SEG105_NAME)
    if seg is None:
        yield ctx.finding(pointer=td.ptr(), actual="(absent)", expected="Totals Data Segment (No. 105)",
                          segment=SEG105_NAME, element=None, note="Totals Request without Segment 105",
                          pattern="missing-105")
    for key, other in td.segments():
        if key == seg_key:
            continue
        stype = _text(other.get("SegmentType"))
        yield ctx.finding(pointer=td.ptr(key), actual=f"{key} ({stype or '?'})",
                          expected="only the Totals Data Segment (No. 105)", segment=key, element=None,
                          note="Totals Request carries a segment other than No. 105",
                          pattern="has-segment-100" if stype == "100" else "extra-segment")
    header = td.header()
    wanted = ctx.params.get("number_of_segments", "01")
    actual = _text(header.get("NumberofSegments")) if "NumberofSegments" in header else None
    if actual != wanted:
        yield ctx.finding(pointer=td.ptr("NumberofSegments"), actual=actual if actual is not None else "(absent)",
                          expected=wanted, corrected=wanted, note="fixed value for Totals Request",
                          pattern="number-of-segments")


def _required_text(seg, field):
    return _text(seg.get(field)) if field in seg else None


def _simple_field_finding(ctx, td, seg_key, field, actual, expected, note, pattern, corrected=None):
    return ctx.finding(pointer=td.ptr(seg_key, field), actual=actual if actual is not None else "(absent)",
                       expected=expected, corrected=corrected, segment=seg_key, element=field, note=note,
                       pattern=pattern)


@check("REQ-TOT-003")
def tot_prompt_code(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    wanted = ctx.params.get("prompt_code", "990")
    actual = _required_text(seg, "PromptCode")
    if actual != wanted:
        yield _simple_field_finding(ctx, td, seg_key, "PromptCode", actual, wanted,
                                    "Totals Data Segment Prompt Code is a fixed value",
                                    "empty" if not actual else "wrong-value", corrected=wanted)


@check("REQ-TOT-004")
def tot_information_byte(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    valid = tuple(ctx.params.get("valid_values", ["0", "1"]))
    actual = _required_text(seg, "InformationByte")
    if actual not in valid:
        yield _simple_field_finding(ctx, td, seg_key, "InformationByte", actual, " or ".join(valid),
                                    "Totals request must be single-message (0) or multimessage (1)",
                                    "empty" if not actual else "invalid-value")


@check("REQ-TOT-005")
def tot_version_fields(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    lengths = ctx.params.get("lengths", {"HardwareVersion": [4, 8], "SoftwareVersion": [8], "FirmwareVersion": [8]})
    for field, allowed in lengths.items():
        actual = _required_text(seg, field)
        expected = " or ".join(str(n) for n in allowed) + " alphanumeric characters"
        if not actual or not actual.strip():
            yield _simple_field_finding(ctx, td, seg_key, field, actual, expected, "required for Totals Request",
                                        "empty")
        elif len(actual) not in allowed:
            yield _simple_field_finding(ctx, td, seg_key, field, actual, expected, f"length {len(actual)}",
                                        "length")
        elif not _ALNUM_PADDED.match(actual):
            yield _simple_field_finding(ctx, td, seg_key, field, actual, expected,
                                        "not alphanumeric (left-justified, space-filled)", "charset")


@check("REQ-TOT-006")
def tot_totals_date(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    codes = set(ctx.params.get("codes", DEFAULT_TOTALS_DATE_CODES))
    actual = _required_text(seg, "TotalsDate")
    expected = "MMDDYY settlement date or one of " + "/".join(sorted(codes))
    if not actual:
        yield _simple_field_finding(ctx, td, seg_key, "TotalsDate", actual, expected, "required field", "empty")
    elif not (len(actual) == 6 and actual.isdigit()):
        yield _simple_field_finding(ctx, td, seg_key, "TotalsDate", actual, expected, "not six digits", "format")
    elif actual not in codes and not _valid_mmddyy(actual):
        yield _simple_field_finding(ctx, td, seg_key, "TotalsDate", actual, expected,
                                    "neither a Totals Date code nor a valid MMDDYY date", "invalid-date")


@check("REQ-TOT-007")
def tot_total_amount_and_count_formats(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    actual = _required_text(seg, "GrandTotal")
    if not (actual and len(actual) == 8 and actual.isdigit()):
        yield _simple_field_finding(ctx, td, seg_key, "GrandTotal", actual, "8 digits (00000000-99999999)",
                                    "Grand Total is required, fixed length 8", "grand-total-format")
    for group in _groups(seg, CATEGORY_FIELDS):
        if not any(group["values"].values()) and not group["present"]:
            continue
        count = group["values"]["CardTypeTotalCount"]
        amount = group["values"]["CardTypeTotalAmount"]
        if not (len(count) == 5 and count.isdigit() and int(count) >= 1):
            yield ctx.finding(actual=count if "CardTypeTotalCount" in group["present"] else "(absent)",
                              expected="5 digits 00001-99999", note=f"category {group['index'] + 1} count",
                              pattern="count-zero" if count == "00000" else "count-format",
                              **_loc(td, seg_key, group["where"]["CardTypeTotalCount"]))
        if not (len(amount) == 8 and amount.isdigit()):
            yield ctx.finding(actual=amount if "CardTypeTotalAmount" in group["present"] else "(absent)",
                              expected="8 digits 00000000-99999999", note=f"category {group['index'] + 1} amount",
                              pattern="amount-format", **_loc(td, seg_key, group["where"]["CardTypeTotalAmount"]))


@check("REQ-TOT-008")
def tot_card_label(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    labels = tuple(ctx.params.get("card_labels", DEFAULT_CARD_LABELS))
    for group in _groups(seg, CATEGORY_FIELDS):
        if not any(group["values"].values()) and not group["present"]:
            continue
        value = group["values"]["CardLabel"]
        code = value.rstrip(" ")
        if len(value) == 4 and code in labels and not value.startswith(" "):
            continue
        if not value.strip():
            note, pattern = "required Card Label not populated", "empty"
        elif value.strip() not in labels:
            note, pattern = f"'{value.strip()}' is not a Card Label code", "unknown-label"
        else:
            note, pattern = "must be 4 characters, left-aligned and space-filled", "padding"
        corrected = code.strip().ljust(4) if code.strip() in labels else None
        yield ctx.finding(actual=value if "CardLabel" in group["present"] else "(absent)",
                          expected="one of " + "/".join(labels) + ", left-aligned, space-filled to 4",
                          corrected=corrected, note=f"category {group['index'] + 1}: {note}", pattern=pattern,
                          **_loc(td, seg_key, group["where"]["CardLabel"]))


@check("REQ-TOT-009")
def tot_currency_code(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    valid = set(ctx.params.get("currency_codes", ()))
    actual = _required_text(seg, "CurrencyCode")
    if not actual:
        return  # optional
    if not (len(actual) == 3 and actual.isdigit()):
        yield _simple_field_finding(ctx, td, seg_key, "CurrencyCode", actual, "3-digit Appendix L code",
                                    "not three digits", "format")
    elif valid and actual not in valid:
        yield _simple_field_finding(ctx, td, seg_key, "CurrencyCode", actual, "3-digit Appendix L code",
                                    "code not listed in Appendix L", "not-in-appendix-l")


@check("REQ-TOT-010")
def tot_password(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    width = int(ctx.params.get("width", 6))
    actual = _required_text(seg, "Password")
    expected = f"merchant password: up to {width} digits, right-aligned with spaces to {width}"
    if not actual or not actual.strip():
        yield _simple_field_finding(ctx, td, seg_key, "Password", actual, expected,
                                    "Password is required for a Totals Request", "missing")
    elif not (len(actual) == width and re.fullmatch(r" *[0-9]+", actual)):
        corrected = actual.strip().rjust(width) if actual.strip().isdigit() and len(actual.strip()) <= width else None
        yield _simple_field_finding(ctx, td, seg_key, "Password", actual, expected,
                                    "Password must be digits right-aligned with spaces", "format", corrected=corrected)


@check("REQ-TOT-011")
def tot_employee_number(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    actual = _required_text(seg, "EmployeeNumber")
    if actual and not (len(actual) == 4 and actual.isdigit()):
        yield _simple_field_finding(ctx, td, seg_key, "EmployeeNumber", actual, "4 digits (1111 if none assigned)",
                                    "Employee Number is a fixed four-digit field", "format")


@check("REQ-TOT-012")
def tot_category_order(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    labels = list(ctx.params.get("card_labels", DEFAULT_CARD_LABELS))
    seen = {}
    last_rank = -1
    for group in _groups(seg, CATEGORY_FIELDS):
        code = group["values"]["CardLabel"].strip()
        if code not in labels:
            continue  # unknown labels are reported by REQ-TOT-008
        rank = labels.index(code)
        loc = _loc(td, seg_key, group["where"]["CardLabel"])
        if code in seen:
            yield ctx.finding(actual=f"{code} repeated (categories {seen[code] + 1} and {group['index'] + 1})",
                              expected="each card type at most once", note="duplicate category", pattern="duplicate",
                              **loc)
        elif rank < last_rank:
            yield ctx.finding(actual=f"{code} after {labels[last_rank]}", expected="order " + ",".join(labels),
                              note="category totals out of the documented order", pattern="out-of-order", **loc)
        seen.setdefault(code, group["index"])
        last_rank = max(last_rank, rank)


@check("REQ-TOT-013")
def tot_grand_total_consistency(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    excluded = set(ctx.params.get("excluded_labels", DEFAULT_GRAND_TOTAL_EXCLUDED_LABELS))
    labels = set(ctx.params.get("card_labels", DEFAULT_CARD_LABELS))
    grand = _required_text(seg, "GrandTotal") or ""
    if not (len(grand) == 8 and grand.isdigit()):
        return  # format reported by REQ-TOT-007
    groups = [g for g in _groups(seg, CATEGORY_FIELDS) if any(g["values"].values()) or g["present"]]
    total = 0
    for group in groups:
        code = group["values"]["CardLabel"].strip()
        amount = group["values"]["CardTypeTotalAmount"]
        if code not in labels or not (len(amount) == 8 and amount.isdigit()):
            return  # label/amount format reported by REQ-TOT-007/008
        if code not in excluded:
            total += int(amount)
    if total == int(grand):
        return
    candidates = [(seg_key, _field_where("GrandTotal"))]
    candidates += [(seg_key, g["where"]["CardTypeTotalAmount"]) for g in groups]
    at_seg, at_where = _pick_location(ctx, candidates)
    included = [g["values"]["CardLabel"].strip() for g in groups if g["values"]["CardLabel"].strip() not in excluded]
    wanted = f"{total:08d}"
    yield ctx.finding(actual=grand, expected=wanted, corrected=wanted if at_where[1] == "GrandTotal" else None,
                      **_loc(td, at_seg, at_where),
                      note=f"sum of category amounts counted in the grand total ({','.join(included) or 'none'}) "
                           f"= {total}", pattern="grand-total-mismatch")


@check("REQ-TOT-014")
def tot_terminal_and_sequence(ctx):
    td, seg_key, seg = _seg105(ctx)
    if seg is None:
        return
    max_tid = int(ctx.params.get("terminal_identifier_max", 22))
    tid = _required_text(seg, "TerminalIdentifier")
    if not tid:
        yield _simple_field_finding(ctx, td, seg_key, "TerminalIdentifier", tid,
                                    f"1-{max_tid} alphanumeric characters", "required for all messages", "tid-empty")
    elif len(tid) > max_tid or not _ALNUM.match(tid):
        yield _simple_field_finding(ctx, td, seg_key, "TerminalIdentifier", tid,
                                    f"1-{max_tid} alphanumeric characters", "length or character set",
                                    "tid-format")
    seq = _required_text(seg, "SequenceNumber")
    if not (seq and len(seq) == 6 and seq.isdigit() and seq != "000000"):
        yield _simple_field_finding(ctx, td, seg_key, "SequenceNumber", seq, "6 digits 000001-999999",
                                    "required fixed six-digit field", "seq-empty" if not seq else "seq-format")
