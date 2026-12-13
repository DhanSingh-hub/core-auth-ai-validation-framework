"""Extended request-level checks (ATL105 2026-5).

Non-core segment layouts (Data Segments 101, 103, 108, 110, 113, 123 and 135), Segment 111 tables 005, 009, 010 and
029, debit follow-up track data, and the chapter 10 program rules (supported transaction types, cash back) that the
core families do not cover. Program rules read the test case's declared legs, so they also run for BRs without test
data.
"""

import re

from ..jsonio import pointer
from ..model import td_key
from ..registry import check
from .lif_prg import ABSENT, FIN_MESSAGES, TT_LABEL, _selection, _text, _vi_item, flow

NFC_SEG = "NFC Payment Tokenization Data Segment"
LOYALTY_SEG = "Loyalty Card Data Segment"
FLEET_SEG = "Fleet Data Segment"
TAC_MICR = re.compile(r"T\d{9}A\d+C\d+")
WIC_DISCOUNT = re.compile(r"(?:9752\d{3}[0CD]\d{12}){1,2}")
TRACK_READ_MODES = ("90", "91", "80", "02")
INDEX_SUFFIX = re.compile(r"\s*\[\d+\]$")
CHECK_FIELD_LABELS = {"DriversLicense": "the driver's license number", "StateCode": "the alphabetical State Code (Appendix D)",
                      "DateofBirth": "the date of birth (MMDDYYYY)"}


# --- helpers -------------------------------------------------------------------------------------------------------
def _blank(value) -> bool:
    return _text(value).strip() == ""


def _td(ctx):
    td = ctx.step.td if ctx.step is not None else None
    return td if td is not None and not td.error and td.message is not None else None


def _named(td, name):
    seg = (td.message or {}).get(name)
    return (name, seg) if isinstance(seg, dict) else (None, None)


def _entry_mode(td):
    seg_key, index, item = _vi_item(td, "005")
    return _text((item or {}).get("VariableInformation")).strip(), seg_key, index


def _vi_finding(ctx, td, seg_key, index, item, **kw):
    return ctx.finding(pointer=td.ptr(seg_key, "VariableInformationSection", index, "VariableInformation"),
                       actual=item.get("VariableInformation", ABSENT), segment=seg_key, element="VariableInformationSection",
                       item_index=index, sub_field="VariableInformation", **kw)


def _node(ctx):
    return flow(ctx.tc).node(ctx.step) if ctx.tc is not None and ctx.step is not None else None


def _transaction_type(ctx):
    node = _node(ctx)
    return (node.tt if node is not None and node.tt else _text((ctx.step.leg or {}).get("code")).strip()) or None


def _legs(tc):
    return [(i, leg) for i, leg in enumerate(tc.raw.get("tx_legs") or []) if isinstance(leg, dict)]


# --- MSG: Segment Type of non-core segments ---------------------------------------------------------------------
def _segment_type(ctx, name, fixed):
    td = _td(ctx)
    key, seg = _named(td, name) if td else (None, None)
    if seg is None:
        return
    value = seg.get("SegmentType", ABSENT)
    if _text(value).strip() != fixed:
        yield ctx.finding(pointer=td.ptr(key, "SegmentType"), actual=value, expected=fixed, corrected=fixed, segment=key,
                          element="SegmentType", note=f"{name} (Data Segment No. {fixed})",
                          pattern="segment-type-empty" if _blank(value) else "segment-type-wrong")


@check("REQ-MSG-008")
def nfc_segment_type(ctx):
    yield from _segment_type(ctx, NFC_SEG, "123")


@check("REQ-MSG-009")
def loyalty_segment_type(ctx):
    yield from _segment_type(ctx, LOYALTY_SEG, "108")


# --- PRS: presence rules of non-core segments ---------------------------------------------------------------------
@check("REQ-PRS-006")
def token_pan_suffix_in_request(ctx):
    td = _td(ctx)
    key, seg = _named(td, NFC_SEG) if td else (None, None)
    if seg is None or _blank(seg.get("TokenPANSuffix")):
        return
    yield ctx.finding(pointer=td.ptr(key, "TokenPANSuffix"), actual=seg.get("TokenPANSuffix"),
                      expected="(empty) - the authorizer returns the Token PAN Suffix in the response", corrected="",
                      segment=key, element="TokenPANSuffix", note="Element 197 populated in a request",
                      pattern="token-pan-suffix-in-request")


@check("REQ-PRS-007")
def loyalty_program_id_required(ctx):
    td = _td(ctx)
    key, seg = _named(td, LOYALTY_SEG) if td else (None, None)
    if seg is None or not _blank(seg.get("LoyaltyProgramID")):
        return
    yield ctx.finding(pointer=td.ptr(key, "LoyaltyProgramID"), actual=seg.get("LoyaltyProgramID", ABSENT),
                      expected="the loyalty card's program ID (up to 6 digits; required)", segment=key,
                      element="LoyaltyProgramID", note="Loyalty Card Data Segment field 3", pattern="loyalty-program-id-empty")


@check("REQ-PRS-008")
def loyalty_expiration_reserved(ctx):
    td = _td(ctx)
    key, seg = _named(td, LOYALTY_SEG) if td else (None, None)
    value = _text((seg or {}).get("ExpirationDate")).strip()
    if seg is None or not value:
        return
    valid_mmyy = len(value) == 4 and value.isdigit() and 1 <= int(value[:2]) <= 12
    yield ctx.finding(pointer=td.ptr(key, "ExpirationDate"), actual=seg.get("ExpirationDate"),
                      expected="(empty) - reserved for future use", corrected="", segment=key, element="ExpirationDate",
                      note="" if valid_mmyy else f"{value} is not a valid MMYY date either",
                      pattern="reserved-expiration-date-populated")


@check("REQ-PRS-009")
def check_account_number_micr(ctx):
    td = _td(ctx)
    if td is None:
        return
    ck_key, ck = td.segment("110")
    k100, s100 = td.segment("100")
    if ck is None or s100 is None:
        return
    micr = _text(ck.get("MICRData")).strip()
    acct = _text(s100.get("AccountNumber")).strip()
    license_no = _text(ck.get("DriversLicense")).strip()
    if not micr or (acct and (acct in micr or (license_no and acct == license_no))):
        return
    yield ctx.finding(pointer=td.ptr(k100, "AccountNumber"), actual=s100.get("AccountNumber", ABSENT),
                      expected=f"the check's MICR data (first 23 bytes: {micr[:23]}) or the driver's license number",
                      segment=k100, element="AccountNumber", note=f"MICR Data of Segment 110: {micr}",
                      pattern="check-account-number-not-micr")


@check("REQ-PRS-010")
def manual_check_number(ctx):
    td = _td(ctx)
    ck_key, ck = td.segment("110") if td else (None, None)
    if ck is None:
        return
    mode, _, _ = _entry_mode(td)
    if not mode.startswith("01") or not _blank(ck.get("CheckNumber")):
        return
    yield ctx.finding(pointer=td.ptr(ck_key, "CheckNumber"), actual=ck.get("CheckNumber", ABSENT),
                      expected="the check number (up to 8 characters; required for manually keyed check data)",
                      segment=ck_key, element="CheckNumber", note=f"POS Entry Mode {mode} (manual/keyed)",
                      pattern="manual-check-without-check-number")


@check("REQ-PRS-011")
def manual_check_identity(ctx):
    td = _td(ctx)
    ck_key, ck = td.segment("110") if td else (None, None)
    if ck is None:
        return
    mode, _, _ = _entry_mode(td)
    if not mode.startswith("01"):
        return
    certegy = "CERTEGY" in _selection(ctx, "network")
    required = ("DriversLicense", "StateCode", "DateofBirth") if certegy else ("DriversLicense", "StateCode")
    processor = "Certegy" if certegy else "ECA/TeleCheck service"
    for field in required:
        if _blank(ck.get(field)):
            yield ctx.finding(pointer=td.ptr(ck_key, field), actual=ck.get(field, ABSENT),
                              expected=f"{CHECK_FIELD_LABELS[field]} - required by {processor} for manual check entry",
                              segment=ck_key, element=field, note=f"POS Entry Mode {mode} (manual entry)",
                              pattern=f"manual-check-missing-{field}")


@check("REQ-PRS-012")
def eca_void_trace_id(ctx):
    td = _td(ctx)
    eca_key, eca = td.segment("113") if td else (None, None)
    if eca is None:
        return
    tt = _transaction_type(ctx)
    if tt not in ("8", "C") or not _blank(eca.get("ECATeleCheckTraceID")):
        return
    yield ctx.finding(pointer=td.ptr(eca_key, "ECATeleCheckTraceID"), actual=eca.get("ECATeleCheckTraceID", ABSENT),
                      expected="the ECA/TeleCheck Trace ID of the original transaction", segment=eca_key,
                      element="ECATeleCheckTraceID", note=f"void request ({TT_LABEL.get(tt, tt)})",
                      pattern="eca-void-without-trace-id")


@check("REQ-PRS-013")
def fleet_segment_required(ctx):
    td = _td(ctx)
    if td is None or td.message_name not in FIN_MESSAGES:
        return
    if td.segment("101")[1] is not None or isinstance((td.message or {}).get(FLEET_SEG), dict):
        return
    yield ctx.finding(pointer=td.ptr(FLEET_SEG), actual=ABSENT, expected="Fleet Data Segment (Data Segment No. 101)",
                      segment=FLEET_SEG, note=f"{td.message_name} of a fleet card program", pattern="fleet-segment-missing")


# --- FLD: field content of non-core segments ------------------------------------------------------------------------
@check("REQ-FLD-009")
def alternate_micr_with_tac(ctx):
    td = _td(ctx)
    ck_key, ck = td.segment("110") if td else (None, None)
    if ck is None or _text(ck.get("AlternateMICRIND")).strip() != "Y":
        return
    micr = _text(ck.get("MICRData")).strip()
    if not TAC_MICR.fullmatch(micr):
        return
    yield ctx.finding(pointer=td.ptr(ck_key, "AlternateMICRIND"), actual=ck.get("AlternateMICRIND"),
                      expected="(empty) for TAC-format MICR data - Y only with RAW TOAD MICR data", corrected="",
                      segment=ck_key, element="AlternateMICRIND", note=f"MICR Data {micr} is in TAC format (T...A...C...)",
                      pattern="alternate-micr-y-with-tac-micr")


def _tag_length_data(value: str) -> bool:
    i = 0
    while i < len(value):
        head = value[i:i + 6]
        if len(head) < 6 or not head.isdigit():
            return False
        i += 6 + int(head[3:])
        if i > len(value):
            return False
    return bool(value)


@check("REQ-FLD-010")
def moneris_tag_length_data(ctx):
    td = _td(ctx)
    m_key, mseg = td.segment("135") if td else (None, None)
    if mseg is None or _tag_length_data(_text(mseg.get("MonerisData"))):
        return
    value = _text(mseg.get("MonerisData"))
    yield ctx.finding(pointer=td.ptr(m_key, "MonerisData"), actual=mseg.get("MonerisData", ABSENT),
                      expected="complete <tag><len><data> tables, e.g. 001 + 048 + the 48-character SPDH header",
                      segment=m_key, element="MonerisData", note=f"{len(value)} character(s): no complete table",
                      pattern="moneris-data-not-tag-length-data")


@check("REQ-FLD-011")
def wic_discount_amount_format(ctx):
    td = _td(ctx)
    e_key, ebt = td.segment("103") if td else (None, None)
    value = _text((ebt or {}).get("WICDiscountAmount")).strip()
    if ebt is None or not value or WIC_DISCOUNT.fullmatch(value):
        return
    yield ctx.finding(pointer=td.ptr(e_key, "WICDiscountAmount"), actual=ebt.get("WICDiscountAmount"),
                      expected="97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)", segment=e_key,
                      element="WICDiscountAmount",
                      note=f"positions 1-2 '{value[:2]}' (97), 3-4 '{value[2:4]}' (52), 5-7 '{value[4:7]}' (currency)",
                      pattern="wic-discount-amount-format")


@check("REQ-FLD-012")
def wic_product_data_format(ctx):
    td = _td(ctx)
    e_key, ebt = td.segment("103") if td else (None, None)
    value = _text((ebt or {}).get("WICProductData"))
    if ebt is None or not value:
        return
    head = value[:4]
    if head.isdigit() and int(head) == len(value) - 4 and int(head) <= 2997:
        return
    yield ctx.finding(pointer=td.ptr(e_key, "WICProductData"), actual=ebt.get("WICProductData"),
                      expected="a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements", segment=e_key,
                      element="WICProductData", note=f"starts with '{head}'; {len(value)} characters in total",
                      pattern="wic-product-data-total-length-mismatch" if head.isdigit() else "wic-product-data-no-total-length")


@check("REQ-FLD-013")
def track2_combined_length(ctx):
    td = _td(ctx)
    k100, s100 = td.segment("100") if td else (None, None)
    if s100 is None:
        return
    mode, _, _ = _entry_mode(td)
    if mode[:2] not in TRACK_READ_MODES:
        return
    acct = _text(s100.get("AccountNumber"))
    disc = _text(s100.get("CardDiscretionaryBlockData"))
    total = len(acct) + len(disc)
    if "^" in disc or len(disc) <= 4 or total <= 37:
        return
    yield ctx.finding(pointer=td.ptr(k100, "CardDiscretionaryBlockData"), actual=s100.get("CardDiscretionaryBlockData"),
                      expected="Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)",
                      segment=k100, element="CardDiscretionaryBlockData",
                      note=f"PAN Entry Mode {mode[:2]}: Account Number {len(acct)} + Card Discretionary Block Data "
                           f"{len(disc)} = {total} characters", pattern=f"track2-over-37-entry-{mode[:2]}")


# --- VI: Segment 111 tables ---------------------------------------------------------------------------------------------
@check("REQ-VI-054")
def uuid_only_when_received(ctx):
    td = _td(ctx)
    seg_key, index, item = _vi_item(td, "029") if td else (None, None, None)
    if item is None:
        return
    for step in ctx.tc.steps:
        if step.index >= ctx.step.index:
            break
        if step.td is not None and not step.td.error:
            _, _, use_uuid = _vi_item(step.td, "028")
            if use_uuid and _text(use_uuid.get("VariableInformation")).strip().upper() == "Y":
                return
    yield _vi_finding(ctx, td, seg_key, index, item,
                      expected="no Table 029 - only on a subsequent transaction whose original received a UUID "
                               "(requested with Table 028 = Y)",
                      note=f"step {ctx.step.index}: no earlier step requested a UUID with Table 028",
                      pattern="uuid-without-original-uuid")


@check("REQ-VI-055")
def entry_mode_10_on_debit(ctx):
    td = _td(ctx)
    if td is None:
        return
    mode, seg_key, index = _entry_mode(td)
    if not mode.startswith("10"):
        return
    _, _, item = _vi_item(td, "005")
    yield _vi_finding(ctx, td, seg_key, index, item,
                      expected="the PAN Entry Mode of the actual debit card read (10 is for Visa, MasterCard, Discover credit "
                               "and Amex credential on file)",
                      note="Table 005 POS Entry Mode on a debit transaction", pattern="entry-mode-10-on-debit")


@check("REQ-VI-056")
def visa_tap_length(ctx):
    td = _td(ctx)
    seg_key, index, item = _vi_item(td, "010") if td else (None, None, None)
    if item is None or len(_text(item.get("VariableInformation"))) == 30:
        return
    yield _vi_finding(ctx, td, seg_key, index, item,
                      expected="30 characters: Visa BID (10) + Visa TAP (12) + TPP/VAR ID (6) + 2 reserved",
                      note=f"{len(_text(item.get('VariableInformation')))} character(s) with Table Length "
                           f"{item.get('VariableInformationLength')}", pattern="visa-tap-not-30")


@check("REQ-VI-057")
def partial_approval_tables_agree(ctx):
    td = _td(ctx)
    seg_key, index, item = _vi_item(td, "009") if td else (None, None, None)
    k100, s100 = td.segment("100") if td else (None, None)
    if item is None or s100 is None:
        return
    t009 = _text(item.get("VariableInformation")).strip()
    e121 = _text(s100.get("PartialApprovalIndicator")).strip()
    if not e121 or t009 == e121:
        return
    yield _vi_finding(ctx, td, seg_key, index, item, expected=f"{e121} - the value of Element 121 in Segment 100",
                      corrected=e121, note=f"Table 009 = {t009}, Element 121 = {e121}",
                      pattern=f"table009-{t009}-element121-{e121}")


# --- LIF: debit follow-up track data -------------------------------------------------------------------------------
@check("REQ-LIF-019")
def debit_followup_track_data(ctx):
    node = _node(ctx)
    if node is None or not node.is_fin or node.kind not in ("completion", "reversal") or node.original is None:
        return
    disc = _text(node.seg.get("CardDiscretionaryBlockData"))
    if len(disc) <= 4:
        return
    yield ctx.finding(pointer=node.td.ptr(node.seg_key, "CardDiscretionaryBlockData"),
                      actual=node.seg.get("CardDiscretionaryBlockData"), expected="the 4-digit expiration date only (YYMM)",
                      corrected=disc[:4] if disc[:4].isdigit() else None, segment=node.seg_key,
                      element="CardDiscretionaryBlockData",
                      note=f"{node.kind} at step {node.step.index}: {len(disc)} characters of card discretionary data",
                      pattern=f"debit-{node.kind}-full-track")


# --- PRG: chapter 10 program rules (declared legs, so they also run without test data) ------------------------------
def _program_transaction_types(ctx, label):
    unsupported = set(ctx.params.get("unsupported_transaction_types") or [])
    networks = _selection(ctx, "network")
    for network, codes in (ctx.params.get("allowed_by_network") or {}).items():
        if network.upper() in networks:
            unsupported -= set(codes)
    for i, leg in _legs(ctx.tc):
        code = _text(leg.get("code")).strip()
        if code in unsupported:
            yield ctx.finding(pointer=pointer("tx_legs", i, "code"), actual=code,
                              expected=f"a transaction type supported for {label}",
                              note=f"step {leg.get('step') or i + 1} ({leg.get('role')}): {TT_LABEL.get(code, code)}",
                              pattern=f"unsupported-{code}")


@check("REQ-PRG-007")
def debit_transaction_types(ctx):
    yield from _program_transaction_types(ctx, "debit card processing")


@check("REQ-PRG-009")
def ebt_transaction_types(ctx):
    yield from _program_transaction_types(ctx, "EBT processing")


@check("REQ-PRG-010")
def pinless_transaction_types(ctx):
    yield from _program_transaction_types(ctx, "PINless POS Debit card processing")


@check("REQ-PRG-012")
def signature_debit_transaction_types(ctx):
    yield from _program_transaction_types(ctx, "Signature Debit card processing")


@check("REQ-PRG-014")
def stored_value_transaction_types(ctx):
    yield from _program_transaction_types(ctx, "stored value card processing")


@check("REQ-PRG-015")
def check_transaction_types(ctx):
    yield from _program_transaction_types(ctx, "check processing (Purchase only)")


@check("REQ-PRG-008")
def debit_tor_of_completion(ctx):
    legs = _legs(ctx.tc)
    for pos in range(1, len(legs)):
        i, leg = legs[pos]
        _, prev = legs[pos - 1]
        if _text(leg.get("code")).strip() == "Z" and prev.get("role") == "completion":
            yield ctx.finding(pointer=pointer("tx_legs", i, "code"), actual="Z",
                              expected="no Time-out Reversal of a debit Completion",
                              note=f"step {leg.get('step') or i + 1} time-out reverses the completion at step "
                                   f"{prev.get('step') or i}", pattern="tor-of-debit-completion")


def _cash_back(ctx, label):
    raw = ctx.tc.raw
    steps = raw.get("steps")
    requests = ([(("steps", i, "request"), st.get("request") or {}) for i, st in enumerate(steps) if isinstance(st, dict)]
                if steps else [(("request",), raw.get("request") or {})])
    for base, request in requests:
        s100 = request.get("Standard Message Data Segment") or {}
        for name, entry in s100.items():
            if td_key(INDEX_SUFFIX.sub("", name)) != "CashAmount" or not isinstance(entry, dict):
                continue
            value = _text(entry.get("value")).strip()
            if value and value.strip("0"):
                yield ctx.finding(pointer=pointer(*base, "Standard Message Data Segment", name, "value"),
                                  actual=entry.get("value"), expected="(empty) - no cash back", corrected="",
                                  note=f"{label}: Cash Amount requested at {'/'.join(map(str, base))}",
                                  pattern=f"cash-back-{label.split()[0].lower()}")
                return


@check("REQ-PRG-011")
def pinless_no_cash_back(ctx):
    yield from _cash_back(ctx, "PINless POS Debit")


@check("REQ-PRG-013")
def signature_debit_no_cash_back(ctx):
    yield from _cash_back(ctx, "Signature Debit")


@check("REQ-PRG-016")
def loyalty_on_transaction_type(ctx):
    td = _td(ctx)
    key, seg = _named(td, LOYALTY_SEG) if td else (None, None)
    if seg is None:
        return
    tt = _transaction_type(ctx)
    if not tt or tt in set(ctx.params.get("allowed_transaction_types") or []):
        return
    yield ctx.finding(pointer=td.ptr(key, "SegmentType"), actual=seg.get("SegmentType", ABSENT),
                      expected="no Loyalty Card Data Segment on this transaction type", segment=key, element="SegmentType",
                      note=f"Transaction Type {TT_LABEL.get(tt, tt)}", pattern=f"loyalty-on-{tt}")
