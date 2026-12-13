"""LIF (request lifecycle across the steps of a test case) and PRG (card program fit) checks.

ATL105 2026-5 basis: section 2.3 (time-out reversal flow) and 2.3.4 (TOR rules), section 10.1 (credit card
processing: 10.1.1.2 track support, 10.1.2 supported transaction types, 10.1.2.1 partial approval, 10.1.2.2
Authorization Only Reversal, 10.1.8.2 follow-up track data), 10.14.2.4 (EMV transaction types), Elements 5, 12,
17, 41, 49, 58, 78, 86 and 102, Appendix E (card types), Appendix G (transaction types) and Appendix J (POS entry
modes).

The lifecycle of a test case is rebuilt from the test data actually sent: the Transaction Type in the Prompt Code
of every step decides whether a step is a new transaction or a follow-up. The test case legs (`role`, `follow_on`,
`link_defs[].from_step`, `requires_prior_outcome`) are used only as declarations of intent: to tell a
preauthorized completion from a new purchase, to pick the declared original of a follow-up and to know whether a
partial approval is expected.
"""

from ..jsonio import pointer
from ..registry import check

FIN_MESSAGES = frozenset({"Financial Transaction Request", "EMV Financial Transaction Request"})
EMV_FTR = "EMV Financial Transaction Request"
TOTALS_MESSAGE = "Totals Request"
SEG100, SEG105, SEG111 = "100", "105", "111"
ABSENT = "(absent)"

PURCHASE_TT = frozenset({"0", "4", "6"})       # POS / customer-activated Purchase/Capture, Mail/Phone Purchase
AUTH_TT = frozenset({"3", "5", "B"})           # POS / customer-activated / Mail/Phone Authorization Only
KIND_BY_TT = {"8": "reversal", "C": "reversal", "Z": "tor", "S": "cancellation", "U": "void_return"}
ANCHOR_KINDS = ("original", "completion")       # steps that establish a transaction a follow-up can refer to
FOLLOW_UP_KINDS = ("completion", "reversal", "tor", "cancellation", "void_return")
AMOUNT_FIELDS = ("FuelPurchaseAmount", "NonfuelAmount", "TaxAmount", "CashAmount")

TT_LABEL = {
    "0": "POS Purchase/Capture", "3": "POS Authorization Only", "4": "Customer-activated Purchase/Capture",
    "5": "Customer-activated Authorization Only", "6": "Mail/Phone Purchase", "7": "Merchandise return",
    "8": "Purchase reversal", "9": "Special transaction", "A": "Account Verification",
    "B": "Mail/Phone Authorization Only", "C": "Mail/Phone Reversal", "D": "RBC Loyalty Lookup",
    "E": "Balance Inquiry", "K": "Activate", "L": "Deactivate", "M": "Balance Merge", "N": "Replace Card",
    "Q": "Recharge Card", "S": "Cancellation", "T": "Token Registration", "U": "Void of a Merchandise Return",
    "V": "Loyalty advice function", "Z": "Time-out Reversal",
}
KIND_LABEL = {
    "original": "new transaction", "completion": "preauthorized completion", "reversal": "reversal/void",
    "tor": "time-out reversal", "cancellation": "Authorization Only Reversal (cancellation)",
    "void_return": "void of merchandise return",
}


# --- small value helpers ---------------------------------------------------------------------------------------
def _text(value) -> str:
    return "" if value is None else (value if isinstance(value, str) else str(value))


def _blank(value) -> bool:
    return _text(value).strip() == ""


def _shown(seg: dict, field: str):
    return seg[field] if field in seg else ABSENT


def _amount(value) -> int:
    text = _text(value).strip()
    return int(text) if text.isdigit() else 0


def _tt_label(tt) -> str:
    return f"{tt} ({TT_LABEL[tt]})" if tt in TT_LABEL else _text(tt) or ABSENT


def _prompt(seg: dict):
    """(Transaction Type, Card Type) of a Prompt Code given as {TransactionType, CardType} or as a string."""
    pc = seg.get("PromptCode")
    if isinstance(pc, dict):
        return _text(pc.get("TransactionType")).strip() or None, _text(pc.get("CardType")).strip() or None
    pc = _text(pc).strip()
    if len(pc) == 4:
        return pc[0], pc[1:]
    return None, pc or None


def _prompt_ptr(node, part: str) -> str:
    if isinstance(node.seg.get("PromptCode"), dict):
        return node.td.ptr(node.seg_key, "PromptCode", part)
    return node.td.ptr(node.seg_key, "PromptCode")


def _vi_item(td, table_id: str):
    """(segment_key, item_index, item) of the first Variable Information item with the given table id."""
    seg_key, seg = td.segment(SEG111)
    for index, item in enumerate((seg or {}).get("VariableInformationSection") or []):
        if isinstance(item, dict) and _text(item.get("VariableInformationIndicator")).strip() == table_id:
            return seg_key, index, item
    return None, None, None


def _selection(ctx, key: str) -> set:
    br = getattr(ctx.delivery, "br", None) or {}
    return {_text(x).strip().upper() for x in ((br.get("selection") or {}).get(key) or [])}


def _prior_outcome(node) -> str:
    return _text((node.step.leg or {}).get("requires_prior_outcome")).strip().lower()


# --- lifecycle model of one test case ----------------------------------------------------------------------------
class Node:
    """One sent request of a test case, classified by the Transaction Type of its Prompt Code."""

    __slots__ = ("step", "td", "seg_key", "seg", "is_fin", "tt", "ct", "kind", "original", "root", "order")

    def __init__(self, step, seg_key, seg, is_fin, order):
        self.step, self.td, self.seg_key, self.seg = step, step.td, seg_key, seg
        self.is_fin, self.order = is_fin, order
        self.tt, self.ct = _prompt(seg) if is_fin else (None, None)
        self.kind, self.original, self.root = "original", None, None


class Flow:
    def __init__(self, tc):
        self.tc = tc
        self.nodes = []
        for step in tc.steps:
            td = step.td
            if td is None or td.error:
                continue
            if td.message_name in FIN_MESSAGES:
                seg_key, seg = td.segment(SEG100)
            elif td.message_name == TOTALS_MESSAGE:
                seg_key, seg = td.segment(SEG105)
            else:
                continue
            if seg is None:
                continue
            self.nodes.append(Node(step, seg_key, seg, td.message_name in FIN_MESSAGES, len(self.nodes)))
        self.fin = [n for n in self.nodes if n.is_fin]
        self.by_step = {id(n.step): n for n in self.nodes}
        by_index = {}
        for pos, node in enumerate(self.fin):
            anchor = next((m for m in reversed(self.fin[:pos]) if m.kind in ANCHOR_KINDS), None)
            role = node.step.role
            if node.tt in KIND_BY_TT:
                node.kind = KIND_BY_TT[node.tt]
            elif role == "completion" or (node.tt in PURCHASE_TT and anchor is not None and anchor.tt in AUTH_TT
                                          and (node.step.leg or {}).get("follow_on")):
                node.kind = "completion"
            if node.kind != "original":
                node.original = self._declared(node, by_index) or anchor
            node.root = node if node.original is None else (node.original.root or node.original)
            by_index.setdefault(node.step.index, node)

    @staticmethod
    def _declared(node, by_index):
        """Original named by the leg's link definitions (intent only), resolved through earlier follow-ups."""
        steps = [ld.get("from_step") for ld in (node.step.leg or {}).get("link_defs") or [] if isinstance(ld, dict)]
        seq = [ld.get("from_step") for ld in (node.step.leg or {}).get("link_defs") or []
               if isinstance(ld, dict) and ld.get("element_name") == "Sequence Number"]
        for ref in seq + steps:
            if isinstance(ref, int) and ref < node.step.index and ref in by_index:
                target = by_index[ref]
                while target is not None and target.kind not in ANCHOR_KINDS:
                    target = target.original
                return target
        return None

    def node(self, step):
        return self.by_step.get(id(step))


_CACHE = {"tc": None, "flow": None}


def flow(tc) -> Flow:
    if _CACHE["tc"] is not tc:
        _CACHE["flow"] = Flow(tc)
        _CACHE["tc"] = tc
    return _CACHE["flow"]


def _node(ctx):
    if ctx.tc is None or ctx.step is None:
        return None
    return flow(ctx.tc).node(ctx.step)


def _leg_ptr(tc, step, field: str = "code") -> str:
    for index, leg in enumerate(tc.raw.get("tx_legs") or []):
        if leg is step.leg:
            return pointer("tx_legs", index, field)
    return step.tc_ptr()


def _where(node) -> str:
    return f"step {node.step.index} ({_tt_label(node.tt)})"


# --- LIF: Sequence Number ------------------------------------------------------------------------------------------
@check("REQ-LIF-001")
def followup_sequence_number(ctx):
    node = _node(ctx)
    if node is None or node.kind not in FOLLOW_UP_KINDS or node.original is None:
        return
    want = _text(node.original.seg.get("SequenceNumber")).strip()
    have = _text(node.seg.get("SequenceNumber"))
    if want and have.strip() != want:
        yield ctx.finding(
            pointer=node.td.ptr(node.seg_key, "SequenceNumber"), actual=_shown(node.seg, "SequenceNumber"),
            expected=want, corrected=want, segment=node.seg_key, element="SequenceNumber",
            note=f"{KIND_LABEL[node.kind]} at {_where(node)} must reuse the Sequence Number of original "
                 f"{_where(node.original)}", pattern=f"{node.kind}-sequence-differs")


@check("REQ-LIF-002")
def new_transaction_sequence_unique(ctx):
    node = _node(ctx)
    if node is None or node.kind != "original":
        return
    have = _text(node.seg.get("SequenceNumber")).strip()
    if not have:
        return
    for earlier in flow(ctx.tc).nodes[:node.order]:
        if _text(earlier.seg.get("SequenceNumber")).strip() == have:
            yield ctx.finding(
                pointer=node.td.ptr(node.seg_key, "SequenceNumber"), actual=have,
                expected=f"a new Sequence Number (not used by step {earlier.step.index})",
                segment=node.seg_key, element="SequenceNumber",
                note=f"new request at step {node.step.index} reuses the Sequence Number of step {earlier.step.index}",
                pattern="new-request-reuses-sequence")
            return


# --- LIF: Approval Number -----------------------------------------------------------------------------------------
@check("REQ-LIF-003")
def followup_approval_number_present(ctx):
    node = _node(ctx)
    if node is None or node.kind not in ("completion", "reversal", "cancellation"):
        return
    if _blank(node.seg.get("ApprovalNumber")):
        origin = f" of step {node.original.step.index}" if node.original is not None else ""
        yield ctx.finding(
            pointer=node.td.ptr(node.seg_key, "ApprovalNumber"), actual=_shown(node.seg, "ApprovalNumber"),
            expected=f"the Approval Number returned for the original transaction{origin} (6 characters)",
            segment=node.seg_key, element="ApprovalNumber",
            note=f"{KIND_LABEL[node.kind]} at {_where(node)} has no Approval Number",
            pattern=f"{node.kind}-approval-number-missing")


@check("REQ-LIF-004")
def new_purchase_without_approval_number(ctx):
    node = _node(ctx)
    if node is None or not node.is_fin or node.kind != "original" or node.tt not in PURCHASE_TT:
        return
    value = node.seg.get("ApprovalNumber")
    if not _blank(value):
        yield ctx.finding(
            pointer=node.td.ptr(node.seg_key, "ApprovalNumber"), actual=value,
            expected="no Approval Number (empty) on a purchase that must be authorized online", corrected="",
            segment=node.seg_key, element="ApprovalNumber",
            note=f"new purchase at {_where(node)} carries an Approval Number and would be treated as preauthorized",
            pattern=f"new-purchase-{node.tt}-has-approval-number")


# --- LIF: device and card data on follow-ups ----------------------------------------------------------------------
@check("REQ-LIF-005")
def tor_same_terminal(ctx):
    node = _node(ctx)
    if node is None or node.kind != "tor" or node.original is None:
        return
    want = _text(node.original.seg.get("TerminalIdentifier"))
    if want.strip() and _text(node.seg.get("TerminalIdentifier")) != want:
        yield ctx.finding(
            pointer=node.td.ptr(node.seg_key, "TerminalIdentifier"), actual=_shown(node.seg, "TerminalIdentifier"),
            expected=want, corrected=want, segment=node.seg_key, element="TerminalIdentifier",
            note=f"time-out reversal at step {node.step.index} is not sent from the device of step "
                 f"{node.original.step.index}", pattern="tor-terminal-differs")


@check("REQ-LIF-006")
def followup_card_data_expiry_only(ctx):
    node = _node(ctx)
    if node is None or node.kind not in FOLLOW_UP_KINDS:
        return
    value = _text(node.seg.get("CardDiscretionaryBlockData"))
    if len(value) == 4 and value.isdigit():
        return
    if not value.strip():
        pattern, corrected = "expiration-date-missing", None
    elif len(value) > 4:
        pattern, corrected = "full-discretionary-data", value[:4] if value[:4].isdigit() else None
    else:
        pattern, corrected = "not-a-4-digit-expiration-date", None
    yield ctx.finding(
        pointer=node.td.ptr(node.seg_key, "CardDiscretionaryBlockData"),
        actual=_shown(node.seg, "CardDiscretionaryBlockData"),
        expected="only the 4-digit expiration date (YYMM), no other discretionary data", corrected=corrected,
        segment=node.seg_key, element="CardDiscretionaryBlockData",
        note=f"{KIND_LABEL[node.kind]} at {_where(node)}; {len(value)} character(s) sent",
        pattern=f"{node.kind}-{pattern}")


@check("REQ-LIF-007")
def followup_expiry_yymm(ctx):
    node = _node(ctx)
    kinds = ctx.params.get("kinds") or ["completion", "reversal", "tor", "cancellation"]
    reversal_codes = set(ctx.params.get("reversal_transaction_types") or ["8"])
    if node is None or node.kind not in kinds or (node.kind == "reversal" and node.tt not in reversal_codes):
        return
    value = _text(node.seg.get("CardDiscretionaryBlockData"))
    if len(value) != 4 or not value.isdigit() or 1 <= int(value[2:]) <= 12:
        return
    looks_mmyy = 1 <= int(value[:2]) <= 12
    yield ctx.finding(
        pointer=node.td.ptr(node.seg_key, "CardDiscretionaryBlockData"), actual=value,
        expected="expiration date in YYMM storage format (positions 3-4 = month 01-12)",
        corrected=value[2:] + value[:2] if looks_mmyy else None,
        segment=node.seg_key, element="CardDiscretionaryBlockData",
        note=f"{KIND_LABEL[node.kind]} at {_where(node)}; positions 3-4 = {value[2:]} is not a month",
        pattern="expiration-date-mmyy" if looks_mmyy else "expiration-date-invalid")


@check("REQ-LIF-008")
def followup_pan_entry_mode(ctx):
    node = _node(ctx)
    if node is None or node.kind not in FOLLOW_UP_KINDS or node.root is None or node.root is node:
        return
    seg_key, index, item = _vi_item(node.td, "005")
    _, _, root_item = _vi_item(node.root.td, "005")
    if item is None or root_item is None:
        return
    have = _text(item.get("VariableInformation"))
    root_mode = _text(root_item.get("VariableInformation"))[:2]
    if len(root_mode) < 2:
        return
    strict = ctx.params.get("strict_90_to_02_kinds") or ["completion", "reversal"]
    lenient = ctx.params.get("lenient_90_or_02_kinds") or ["tor", "cancellation"]
    if root_mode == "90" and node.kind in strict:
        allowed = ("02",)
    elif root_mode == "90" and node.kind in lenient:
        allowed = ("90", "02")
    else:
        allowed = (root_mode,)
    if have[:2] in allowed:
        return
    yield ctx.finding(
        pointer=node.td.ptr(seg_key, "VariableInformationSection", index, "VariableInformation"), actual=have,
        expected=" or ".join(f"PAN entry mode {a}" for a in allowed) + " in positions 1-2",
        corrected=allowed[0] + have[2:], segment=seg_key, element="VariableInformationSection",
        item_index=index, sub_field="VariableInformation",
        note=f"{KIND_LABEL[node.kind]} at {_where(node)}; original step {node.root.step.index} used {root_mode}",
        pattern=f"{node.kind}-entry-{have[:2] or 'empty'}-after-{root_mode}")


# --- LIF: amounts ---------------------------------------------------------------------------------------------------
def _amount_findings(ctx, node, pattern_prefix):
    original = node.original
    have_total = sum(_amount(node.seg.get(f)) for f in AMOUNT_FIELDS)
    want_total = sum(_amount(original.seg.get(f)) for f in AMOUNT_FIELDS)
    if have_total == want_total:
        return
    direction = "partial" if have_total < want_total else "excess"
    for field in AMOUNT_FIELDS:
        have, want = node.seg.get(field), original.seg.get(field)
        if _amount(have) != _amount(want):
            yield ctx.finding(
                pointer=node.td.ptr(node.seg_key, field), actual=_shown(node.seg, field),
                expected=_text(want) or "(empty)", corrected=_text(want), segment=node.seg_key, element=field,
                note=f"{KIND_LABEL[node.kind]} at step {node.step.index} total {have_total} vs original step "
                     f"{original.step.index} requested total {want_total}",
                pattern=f"{pattern_prefix}-{direction}")


@check("REQ-LIF-009")
def reversal_amount_matches_original(ctx):
    node = _node(ctx)
    if node is None or node.kind not in ("reversal", "tor") or node.original is None:
        return
    if _prior_outcome(node) == "partial":
        return
    yield from _amount_findings(ctx, node, f"{node.kind}-amount")


@check("REQ-LIF-010")
def tor_after_partial_approval_amount(ctx):
    node = _node(ctx)
    if node is None or node.kind != "tor" or node.original is None or _prior_outcome(node) != "partial":
        return
    yield from _amount_findings(ctx, node, "tor-after-partial-amount")


# --- LIF: flow structure (test case scope) ------------------------------------------------------------------------
@check("REQ-LIF-011")
def tor_reverses_eligible_transaction(ctx):
    fl = flow(ctx.tc)
    allowed = set(ctx.params.get("tor_original_transaction_types") or sorted(PURCHASE_TT))
    for node in fl.fin:
        if node.kind != "tor" or node.original is None:
            continue
        original = node.original
        if original.tt not in allowed:
            hint = " (an Authorization Only is reversed with a Cancellation, S)" if original.tt in AUTH_TT else ""
            yield ctx.finding(
                pointer=_leg_ptr(ctx.tc, node.step), step=node.step,
                actual=f"time-out reversal at step {node.step.index} reverses step {original.step.index} "
                       f"{_tt_label(original.tt)}",
                expected="a time-out reversal only for a Purchase/Capture (0), customer-activated Purchase/Capture "
                         f"(4) or Mail/Phone Purchase (6){hint}",
                note="TOR of a transaction type that does not allow one", pattern=f"tor-of-{original.tt}")
            continue
        between = [m for m in fl.nodes[original.order + 1:node.order]
                   if not (m.kind == "tor" and m.original is original)]
        if between:
            first = between[0]
            label = "a Totals Request" if not first.is_fin else f"a new request {_tt_label(first.tt)}"
            yield ctx.finding(
                pointer=_leg_ptr(ctx.tc, node.step), step=node.step,
                actual=f"{label} at step {first.step.index} is sent before the time-out reversal at step "
                       f"{node.step.index} of step {original.step.index}",
                expected="the queued time-out reversal sent ahead of the next financial transaction or settlement "
                         "request from the device",
                note="new request sent before the queued TOR", pattern="request-before-queued-tor")


@check("REQ-LIF-012")
def tor_attempt_limit(ctx):
    limit = int(ctx.params.get("max_attempts", 3))
    counts = {}
    for node in flow(ctx.tc).fin:
        if node.kind != "tor" or node.original is None:
            continue
        key = id(node.original)
        counts[key] = counts.get(key, 0) + 1
        if counts[key] == limit + 1:
            yield ctx.finding(
                pointer=_leg_ptr(ctx.tc, node.step), step=node.step,
                actual=f"time-out reversal attempt {limit + 1} at step {node.step.index} for step "
                       f"{node.original.step.index}",
                expected=f"at most {limit} time-out reversal attempts per original transaction",
                note="TOR retried beyond the documented limit", pattern="tor-attempts-exceed-limit")


ORIGINAL_TYPES = {
    "cancellation": ("an Authorization Only (3, 5 or B)", AUTH_TT),
    "completion": ("an Authorization Only (3, 5 or B)", AUTH_TT),
    "void_return": ("a Merchandise return (7)", frozenset({"7"})),
}


@check("REQ-LIF-013")
def followup_original_type(ctx):
    for node in flow(ctx.tc).fin:
        original = node.original
        if node.kind not in ("cancellation", "completion", "void_return", "reversal") or original is None:
            continue
        if node.kind == "reversal" and node.tt == "C":
            label, ok = ("a Mail/Phone Purchase (6) or its completion",
                         original.tt in PURCHASE_TT and node.root is not None and node.root.tt in ("6", "B"))
        elif node.kind == "reversal":
            label, ok = ("a Purchase/Capture (0, 4 or 6) or a preauthorized completion", original.tt in PURCHASE_TT)
        else:
            label, codes = ORIGINAL_TYPES[node.kind]
            ok = original.tt in codes
        if not ok:
            yield ctx.finding(
                pointer=_leg_ptr(ctx.tc, node.step), step=node.step,
                actual=f"{KIND_LABEL[node.kind]} {_tt_label(node.tt)} at step {node.step.index} follows step "
                       f"{original.step.index} {_tt_label(original.tt)}",
                expected=f"{KIND_LABEL[node.kind]} of {label}",
                note="follow-up type does not match its original", pattern=f"{node.kind}-{node.tt}-of-{original.tt}")


ROLE_TT = {
    "purchase": {"0", "4"}, "auth_only": {"3", "5"}, "completion": {"0", "4", "6"}, "reversal": {"8", "C"},
    "void": {"8", "C"}, "timeout_reversal": {"Z"}, "cancellation": {"S"}, "return": {"7"}, "void_return": {"U"},
    "moto_purchase": {"6"}, "moto_auth_only": {"B"}, "moto_reversal": {"C"}, "balance_inquiry": {"E"},
    "account_verification": {"A"}, "split_tender": {"0", "3", "4", "5", "6", "B"},
}


@check("REQ-LIF-014")
def prompt_transaction_type_matches_leg(ctx):
    node = _node(ctx)
    if node is None or not node.is_fin:
        return
    role_tt = ctx.params.get("role_transaction_types") or ROLE_TT
    leg_code = _text(ctx.step.txn_code).strip() or None
    allowed = set(role_tt.get(ctx.step.role) or [])
    problems = []
    if leg_code is not None and node.tt != leg_code:
        problems.append(("leg-code", f"leg code {leg_code}"))
    if allowed and node.tt not in allowed:
        problems.append(("role", f"a code valid for role '{ctx.step.role}' ({', '.join(sorted(allowed))})"))
    if problems:
        yield ctx.finding(
            pointer=_prompt_ptr(node, "TransactionType"), actual=node.tt or ABSENT,
            expected=" and ".join(text for _, text in problems),
            corrected=leg_code if leg_code in (allowed or {leg_code}) else None, segment=node.seg_key,
            element="PromptCode", sub_field="TransactionType",
            note=f"step {node.step.index} role '{ctx.step.role}'",
            pattern="transaction-type-vs-" + "-and-".join(key for key, _ in problems))


# --- LIF: Local Date and Local Time ---------------------------------------------------------------------------------
@check("REQ-LIF-015")
def local_date_time_only_on_capture_and_tor(ctx):
    node = _node(ctx)
    if node is None or not node.is_fin or not node.tt:
        return
    value = node.seg.get("LocalDateandLocalTime")
    if _blank(value):
        return
    allowed = set(ctx.params.get("allowed_transaction_types") or ["0", "4", "Z"])
    if node.kind == "completion":
        allowed |= set(ctx.params.get("completion_transaction_types") or ["0", "4", "6"])
    if _selection(ctx, "program") & set(ctx.params.get("debit_programs") or ["DEBIT"]):
        allowed.add("S")
    if not ctx.params.get("original_purchase_capture_allowed", True) and node.kind == "original":
        allowed -= {"0", "4"}
    if node.tt in allowed:
        return
    yield ctx.finding(
        pointer=node.td.ptr(node.seg_key, "LocalDateandLocalTime"), actual=value,
        expected="empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out "
                 "reversals", corrected="", segment=node.seg_key, element="LocalDateandLocalTime",
        note=f"{KIND_LABEL[node.kind]} at {_where(node)}", pattern=f"local-date-time-on-{node.tt}")


@check("REQ-LIF-016")
def tor_local_date_time_present(ctx):
    node = _node(ctx)
    if node is None or node.kind != "tor":
        return
    if _blank(node.seg.get("LocalDateandLocalTime")):
        yield ctx.finding(
            pointer=node.td.ptr(node.seg_key, "LocalDateandLocalTime"),
            actual=_shown(node.seg, "LocalDateandLocalTime"),
            expected="the terminal local date and time (MMDDYYHHMM)", segment=node.seg_key,
            element="LocalDateandLocalTime", note=f"time-out reversal at step {node.step.index}",
            pattern="tor-local-date-time-missing")


# --- LIF: retries and partial approval -------------------------------------------------------------------------------
@check("REQ-LIF-017")
def retry_uses_same_credentials(ctx):
    node = _node(ctx)
    if node is None or node.kind not in FOLLOW_UP_KINDS or node.original is None:
        return
    fl = flow(ctx.tc)
    first = next((m for m in fl.fin[:fl.fin.index(node)]
                  if m.kind == node.kind and m.tt == node.tt and m.original is node.original), None)
    if first is None:
        return
    for field in ("AccountNumber", "CardDiscretionaryBlockData"):
        want = _text(first.seg.get(field))
        if _text(node.seg.get(field)) != want:
            yield ctx.finding(
                pointer=node.td.ptr(node.seg_key, field), actual=_shown(node.seg, field), expected=want,
                corrected=want, segment=node.seg_key, element=field,
                note=f"retry at step {node.step.index} of the {KIND_LABEL[node.kind]} first sent at step "
                     f"{first.step.index}", pattern=f"retry-{field}-differs")


@check("REQ-LIF-018")
def partial_approval_original_supported(ctx):
    fl = flow(ctx.tc)
    allowed = set(ctx.params.get("partial_approval_transaction_types") or ["0", "3", "5"])
    for pos, node in enumerate(fl.fin):
        if _prior_outcome(node) != "partial":
            continue
        original = node.original
        if original is None:
            original = Flow._declared(node, {m.step.index: m for m in fl.fin[:pos]}) or next(
                (m for m in reversed(fl.fin[:pos]) if m.kind in ANCHOR_KINDS), None)
        if original is None:
            continue
        if original.tt not in allowed:
            yield ctx.finding(
                pointer=_leg_ptr(ctx.tc, node.step, "requires_prior_outcome"), step=node.step,
                actual=f"step {node.step.index} expects a partial approval of step {original.step.index} "
                       f"{_tt_label(original.tt)}",
                expected="a partial approval only of a POS Purchase (0), POS Authorization Only (3) or CAT "
                         "Authorization Only (5)",
                note="partial approval not supported for the original", pattern=f"partial-approval-of-{original.tt}")
        elif _text(original.seg.get("PartialApprovalIndicator")).strip() != "1":
            yield ctx.finding(
                pointer=_leg_ptr(ctx.tc, node.step, "requires_prior_outcome"), step=node.step,
                actual=f"step {original.step.index} Partial Approval Indicator = "
                       f"{_text(original.seg.get('PartialApprovalIndicator')) or ABSENT}",
                expected="Partial Approval Indicator 1 on the original so that a partial approval can be returned",
                note=f"step {node.step.index} expects a partial approval", pattern="partial-approval-indicator-not-1")


# --- PRG: card program fit ----------------------------------------------------------------------------------------
@check("REQ-PRG-001")
def prompt_card_type_matches_program(ctx):
    node = _node(ctx)
    if node is None or not node.is_fin:
        return
    mapping = ctx.params.get("program_card_types") or {"CREDIT": ["020"]}
    allowed = set()
    for program in _selection(ctx, "program"):
        allowed |= set(mapping.get(program) or [])
    if not allowed or node.ct in allowed:
        return
    expected = " or ".join(sorted(allowed))
    yield ctx.finding(
        pointer=_prompt_ptr(node, "CardType"), actual=node.ct or ABSENT, expected=expected,
        corrected=expected if len(allowed) == 1 else None, segment=node.seg_key, element="PromptCode",
        sub_field="CardType", note=f"step {node.step.index}", pattern=f"card-type-{node.ct or 'absent'}")


@check("REQ-PRG-002")
def transaction_type_supported_for_program(ctx):
    node = _node(ctx)
    if node is None or not node.is_fin or not node.tt:
        return
    supported = set(ctx.params.get("supported_transaction_types") or [])
    if node.tt not in supported:
        yield ctx.finding(
            pointer=_prompt_ptr(node, "TransactionType"), actual=node.tt,
            expected="a transaction type supported for credit card processing (" + ", ".join(sorted(supported)) + ")",
            segment=node.seg_key, element="PromptCode", sub_field="TransactionType",
            note=f"step {node.step.index}: {_tt_label(node.tt)}", pattern=f"unsupported-transaction-type-{node.tt}")


@check("REQ-PRG-003")
def customer_activated_flow_types(ctx):
    supported = set(ctx.params.get("customer_activated_transaction_types") or ["4", "5", "Z", "S"])
    cat_originals = set(ctx.params.get("customer_activated_originals") or ["4", "5"])
    for node in flow(ctx.tc).fin:
        root = node.root
        if root is None or root.tt not in cat_originals or node.tt in supported:
            continue
        yield ctx.finding(
            pointer=_leg_ptr(ctx.tc, node.step), step=node.step,
            actual=f"step {node.step.index} {_tt_label(node.tt)} in a customer-activated flow started at step "
                   f"{root.step.index} {_tt_label(root.tt)}",
            expected="a customer-activated credit transaction: Purchase/Capture (4), Authorization Only (5), "
                     "Time-out Reversal (Z) or Authorization Only Reversal (S)",
            note="transaction type not supported for customer-activated credit", pattern=f"cat-flow-{node.tt}")


@check("REQ-PRG-004")
def emv_request_transaction_type(ctx):
    node = _node(ctx)
    if node is None or node.td.message_name != EMV_FTR or not node.tt:
        return
    supported = set(ctx.params.get("emv_transaction_types") or [])
    if node.tt not in supported:
        yield ctx.finding(
            pointer=_prompt_ptr(node, "TransactionType"), actual=node.tt,
            expected="a transaction type supported for EMV card processing (" + ", ".join(sorted(supported)) + ")",
            segment=node.seg_key, element="PromptCode", sub_field="TransactionType",
            note=f"EMV Financial Transaction Request at step {node.step.index}: {_tt_label(node.tt)}",
            pattern=f"emv-request-{node.tt}")


@check("REQ-PRG-005")
def no_cash_back_on_credit(ctx):
    node = _node(ctx)
    if node is None or not node.is_fin:
        return
    value = _text(node.seg.get("CashAmount")).strip()
    if value.isdigit() and int(value) > 0:
        yield ctx.finding(
            pointer=node.td.ptr(node.seg_key, "CashAmount"), actual=node.seg.get("CashAmount"),
            expected="no Cash Amount (empty): cash back is not supported for this card program", corrected="",
            segment=node.seg_key, element="CashAmount", note=f"{KIND_LABEL[node.kind]} at {_where(node)}",
            pattern="cash-back-on-credit")


@check("REQ-PRG-006")
def amount_length_for_card_type(ctx):
    node = _node(ctx)
    if node is None or not node.is_fin:
        return
    if _selection(ctx, "network") & {x.upper() for x in (ctx.params.get("eight_digit_networks") or ["AMEX"])}:
        return
    limit = int(ctx.params.get("max_digits", 7))
    for field in ("FuelPurchaseAmount", "NonfuelAmount"):
        value = _text(node.seg.get(field))
        if len(value) > limit:
            trimmed = value.lstrip("0") or "0"
            yield ctx.finding(
                pointer=node.td.ptr(node.seg_key, field), actual=value, expected=f"at most {limit} digits",
                corrected=trimmed if len(trimmed) <= limit else None, segment=node.seg_key, element=field,
                note=f"{len(value)} digits at step {node.step.index}", pattern=f"{field}-over-{limit}-digits")
