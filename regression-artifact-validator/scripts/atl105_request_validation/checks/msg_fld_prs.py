"""MSG / FLD / PRS family checks for the Standard Message Data Segment (Data Segment No. 100).

ATL105 2026-5 basis: Element 84 (p.406), section 12.1 (pp.223-225), Element 5 (p.368), Element 49 (p.388),
Element 17 (p.375), section 10.14.1 (p.160), section 10.1.8.2 (pp.94-95) and Appendix G (p.545).
The JSON request has no Field Separators; Segment Length is recomputed from the JSON fields as they will be
transmitted: every transmitted field (Segment Type and Segment Length included) is followed by one Field
Separator, a field that is not populated still sends its Field Separator, trailing unpopulated fields are not
transmitted, and the Prompt Code object is Transaction Type + Card Type.
"""

from ..registry import check

SEG100 = "100"
F_TYPE, F_LEN, F_PROMPT = "SegmentType", "SegmentLength", "PromptCode"
F_CDBD, F_CASH, F_APPR, F_LDT = ("CardDiscretionaryBlockData", "CashAmount", "ApprovalNumber",
                                 "LocalDateandLocalTime")
ABSENT = "(absent)"
PURCHASE_TYPES = frozenset({"0", "4", "6"})
CREDIT_CARD_TYPES = frozenset({"020", "080"})
DEBIT_CARD_TYPES = frozenset({"011", "012", "013"})


def text(value):
    if value is None:
        return ""
    if isinstance(value, dict):
        parts = [value.get("TransactionType"), value.get("CardType")]
        parts += [v for k, v in value.items() if k not in ("TransactionType", "CardType")]
        return "".join("" if p is None else str(p) for p in parts)
    return str(value)


def prompt_parts(value):
    if isinstance(value, dict):
        return text(value.get("TransactionType")), text(value.get("CardType"))
    s = text(value)
    if len(s) == 4:
        return s[0], s[1:]
    return "", s


def seg100(ctx):
    td = ctx.step.td
    key, seg = td.segment(SEG100)
    return td, key, seg


def is_capture(step, seg_key, seg, tt):
    role = (step.role or "").lower()
    if "complet" in role or "capture" in role:
        return True
    if tt in PURCHASE_TYPES and text(seg.get(F_APPR)):
        return step.value_kind(seg_key, F_APPR) in ("runtime_link", "carried")
    return False


def expected_length(seg):
    items = [(k, "000" if k == F_LEN else text(v)) for k, v in seg.items()]
    while items and items[-1][1] == "":
        items.pop()
    return sum(len(v) + 1 for _, v in items)


@check("REQ-MSG-007")
def seg100_length_value(ctx):
    td, key, seg = seg100(ctx)
    if seg is None:
        return
    expected = expected_length(seg)
    actual = text(seg.get(F_LEN)) if F_LEN in seg else ABSENT
    if actual.isdigit() and int(actual) == expected:
        return
    data = sum(len(text(v)) for k, v in seg.items() if k != F_LEN) + len(actual if actual != ABSENT else "")
    if actual.isdigit() and int(actual) == data - 1:
        pattern = "data-lengths-minus-1-no-separators"
    elif actual.isdigit() and int(actual) == data:
        pattern = "separators-not-counted"
    elif actual.isdigit() and int(actual) == expected - 1:
        pattern = "last-separator-not-counted"
    elif actual.isdigit():
        pattern = f"delta={int(actual) - expected:+d}"
    else:
        pattern = "not-numeric"
    yield ctx.finding(pointer=td.ptr(key, F_LEN), actual=actual, expected=f"{expected:03d}", segment=key,
                      element=F_LEN, corrected=f"{expected:03d}", pattern=pattern,
                      note=f"fields+separators={expected}; field data only={data}")


@check("REQ-PRS-002")
def approval_on_original_purchase(ctx):
    td, key, seg = seg100(ctx)
    if seg is None or not text(seg.get(F_APPR)):
        return
    tt, _ = prompt_parts(seg.get(F_PROMPT))
    tt = tt or (ctx.step.txn_code or "")
    if tt not in PURCHASE_TYPES or is_capture(ctx.step, key, seg, tt):
        return
    yield ctx.finding(pointer=td.ptr(key, F_APPR), actual=text(seg.get(F_APPR)),
                      expected="(not populated on an original Purchase request)", segment=key, element=F_APPR,
                      corrected="", pattern=f"approval-number-on-original-purchase:tt={tt}")


@check("REQ-PRS-003")
def local_datetime_outside_capture(ctx):
    td, key, seg = seg100(ctx)
    if seg is None or not text(seg.get(F_LDT)):
        return
    tt, ct = prompt_parts(seg.get(F_PROMPT))
    tt = tt or (ctx.step.txn_code or "")
    if tt == "Z" or (tt == "S" and ct in DEBIT_CARD_TYPES) or is_capture(ctx.step, key, seg, tt):
        return
    yield ctx.finding(pointer=td.ptr(key, F_LDT), actual=text(seg.get(F_LDT)),
                      expected="(not populated: only POS/CAT capture, debit cancellation or time-out reversal)",
                      segment=key, element=F_LDT, corrected="", pattern=f"local-datetime-on-tt={tt}")


@check("REQ-PRS-004")
def cash_back_on_visa_mc_credit(ctx):
    td, key, seg = seg100(ctx)
    if seg is None or not text(seg.get(F_CASH)):
        return
    networks = {str(n).upper() for n in ((ctx.delivery.br or {}).get("selection") or {}).get("network") or []}
    _, ct = prompt_parts(seg.get(F_PROMPT))
    if ct != "020" or not networks & {"VISA", "MASTERCARD"}:
        return
    yield ctx.finding(pointer=td.ptr(key, F_CASH), actual=text(seg.get(F_CASH)),
                      expected="(not populated: cash back is not supported for Visa/MasterCard credit)",
                      segment=key, element=F_CASH, corrected="", pattern="cash-back-on-credit")


@check("REQ-FLD-008")
def cdbd_on_credit_follow_up(ctx):
    td, key, seg = seg100(ctx)
    if seg is None:
        return
    cdbd = text(seg.get(F_CDBD))
    tt, ct = prompt_parts(seg.get(F_PROMPT))
    tt = tt or (ctx.step.txn_code or "")
    if not cdbd or ct not in CREDIT_CARD_TYPES:
        return
    if not (tt in ("Z", "S", "8") or is_capture(ctx.step, key, seg, tt)):
        return
    if len(cdbd) == 4 and cdbd.isdigit():
        return
    yield ctx.finding(pointer=td.ptr(key, F_CDBD), actual=cdbd,
                      expected="4-digit expiration date only (no other discretionary data)", segment=key,
                      element=F_CDBD, corrected=None, pattern=f"follow-up-cdbd-len={len(cdbd)}")
