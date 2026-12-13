"""Core structural field checks: Number of Segments (Element 63), Sequence Number (86), Prompt Code (78 / 14)."""

import re

from ..registry import check


@check("REQ-MSG-001")
def number_of_segments(ctx):
    td = ctx.step.td
    actual = td.header().get("NumberofSegments")
    count = len(td.segments())
    ok = isinstance(actual, str) and re.fullmatch(r"\d{1,2}", actual) and int(actual) == count
    if not ok:
        yield ctx.finding(pointer=td.ptr("NumberofSegments"), actual="(absent)" if actual is None else actual,
                          expected=f"{count:02d} ({count} data segment(s) in the message)", corrected=f"{count:02d}",
                          pattern="count-mismatch" if isinstance(actual, str) and actual.isdigit() else "format")


@check("REQ-FLD-001")
def sequence_number_format(ctx):
    td = ctx.step.td
    for seg_key, seg in td.segments():
        if "SequenceNumber" not in seg:
            continue
        value = seg["SequenceNumber"]
        if not (isinstance(value, str) and re.fullmatch(r"[0-9]{6}", value)):
            corrected = value.zfill(6) if isinstance(value, str) and value.isdigit() and len(value) < 6 else None
            yield ctx.finding(pointer=td.ptr(seg_key, "SequenceNumber"), actual=value, expected="six digits (0-9)",
                              corrected=corrected, segment=seg_key, element="SequenceNumber",
                              pattern=f"len={len(value) if isinstance(value, str) else 'n/a'}")


@check("REQ-FLD-002")
def prompt_code_format(ctx):
    td = ctx.step.td
    seg_key, seg = td.segment("100")
    if seg is None or "PromptCode" not in seg:
        return
    pc = seg["PromptCode"]
    if not isinstance(pc, dict):
        yield ctx.finding(pointer=td.ptr(seg_key, "PromptCode"), actual=pc, expected="Transaction Type (1 character) + Card Type (3 characters)",
                          segment=seg_key, element="PromptCode", pattern="not-structured")
        return
    tt, ct = pc.get("TransactionType"), pc.get("CardType")
    if not (isinstance(tt, str) and re.fullmatch(r"[0-9A-Za-z]", tt)):
        yield ctx.finding(pointer=td.ptr(seg_key, "PromptCode", "TransactionType"), actual="(absent)" if tt is None else tt,
                          expected="one alphanumeric Transaction Type character (Appendix G)", segment=seg_key, element="PromptCode",
                          sub_field="TransactionType", pattern="transaction-type-format")
    if not (isinstance(ct, str) and re.fullmatch(r"[0-9A-Za-z]{3}", ct)):
        yield ctx.finding(pointer=td.ptr(seg_key, "PromptCode", "CardType"), actual="(absent)" if ct is None else ct,
                          expected="three alphanumeric Card Type characters (Appendix E)", segment=seg_key, element="PromptCode",
                          sub_field="CardType", pattern="card-type-format")
