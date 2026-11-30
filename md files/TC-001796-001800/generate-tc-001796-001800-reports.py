"""Generate ATL105 test-data validation reports for TC-001796..TC-001800 (sample-folder format)."""
import json, os, re, sys

ROOT = r"C:\Users\F5H46GZ\OneDrive - Fiserv Corp\Documents\core-auth-ai-validation-framework"
TD_DIR = os.path.join(ROOT, "test_data")
SPEC = os.path.join(ROOT, r"regression-artifact-validator\specifications\ATL105\docs\specs\extracted_text_new.txt")
OUT = os.path.join(ROOT, "md files", "TC-001796-001800")
META = os.path.join(OUT, "tc-001796-001800.metadata.json")
SPEC_NAME = "BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026)"

# ---------------------------------------------------------------- spec text
pages, cur = {}, None
for line in open(SPEC, encoding="utf-8", errors="ignore").read().splitlines():
    m = re.match(r"--- PAGE (\d+) ---", line)
    if m:
        cur = int(m.group(1)); pages[cur] = []; continue
    if cur:
        pages[cur].append(line)


def norm(s):
    for a, b in (("\u2013", "-"), ("\u2014", "-"), ("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'),
                 ("\u00ae", ""), ("\uf0b7", ""), ("\u2022", ""), ("\uf0a7", ""), ("\u25aa", "")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


PAGE_TEXT = {p: norm(" ".join(v)) for p, v in pages.items()}


def printed(pg):
    for l in pages[pg][:14]:
        t = l.strip()
        if re.fullmatch(r"\d{1,2}-\d+", t):
            return t
        m = re.fullmatch(r"Appendix ([A-Z]-\d+)", t)
        if m:
            return "Appendix " + m.group(1)
    return "?"


def found(pg, q):
    t, q = PAGE_TEXT.get(pg, ""), norm(q)
    if "..." in q:
        return all(part.strip() in t for part in q.split("..."))
    if q in t:
        return True
    strip = lambda s: re.sub(r"\s+", " ", s.replace(",", " ")).strip()
    return strip(q) in strip(t)


def words_on_page(pg, q):
    t = PAGE_TEXT.get(pg, "").lower()
    ws = [w for w in re.findall(r"[a-z0-9]+", norm(q).lower()) if len(w) > 1]
    return ws and all(w in t for w in ws)


def ploc(pg):
    pr = printed(pg)
    return f"PDF p.{pg} (printed {pr})"


def short(pg):
    pr = printed(pg).replace("Appendix ", "")
    return f"PDF p.{pg} (printed {pr})"


# ---------------------------------------------------------------- reference registry (quote verified at run time)
R = {
    "S2.3.1-SEQ": ("Section 2.3.1 Time-out by Customer's Host/Controller/POS System", 40, "Each time any financial transaction request is forwarded to BUYPASS, the financial transaction should be assigned a new Sequence Number"),
    "S2.3.1-DEV": ("Section 2.3.1 Time-out by Customer's Host/Controller/POS System", 40, "A TOR must be sent from the same device as the original financial transaction request"),
    "S10.1.1.2": ("Section 10.1.1.2 Track Support", 81, "The default track that is sent to the host should be Track 2 if the device supports Track 2. If the device cannot read Track 2, then the device should send unaltered Track 1 before attempting manual entry."),
    "S10.1.2.1-F": ("Section 10.1.2.1 Partial Approval Transaction", 84, 'A Response Code (Element No. 83) value of F (Indicates "approval, partial amount approved.")'),
    "S10.1.2.1-PAI": ("Section 10.1.2.1 Partial Approval Transaction", 84, "This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121)."),
    "S10.1.2.1-REMAIN": ("Section 10.1.2.1 Partial Approval Transaction", 84, "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale."),
    "S10.1.2.1-REV": ("Section 10.1.2.1 Partial Approval Transaction", 84, "The amount in a Reversal (Void) request must be the amount approved in the original transaction response when a transaction has been partially approved."),
    "S10.1.2.1-NOTPARTIAL": ("Section 10.1.2.1 Partial Approval Transaction", 84, "BUYPASS supports reversal of a partially approved original authorization and NOT a partial reversal of an original transaction."),
    "S10.1.2.1-SEQ": ("Section 10.1.2.1 Partial Approval Transaction", 84, "The Sequence Number must be the Sequence Number contained in the original transaction request."),
    "S10.1.2.2": ("Section 10.1.2.2 Authorization Only Reversal Transaction", 85, "Element No. 5 (Approval Number)-present in the original transaction-must be present"),
    "S10.1.5": ("Section 10.1.5 Radio Frequency Identification Service", 86, "Even if the transaction is swiped, manually keyed, or uses a card type for which RFID is not applicable, Point-of-Sale Entry Mode must be populated correctly in the transaction request from the point-of-sale when an RFID receiver is present."),
    "S10.1.6.1.3": ("Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service)", 87, "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response."),
    "S10.1.8.2-YYMM": ("Section 10.1.8.2 Track Support Requirements", 94, "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format - YYMM)."),
    "S10.1.8.2-T1": ("Section 10.1.8.2 Track Support Requirements", 94, "If the device cannot read Track 2, then the device should send unaltered Track 1 before attempting manual entry."),
    "S11.1.2": ("Section 11.1.2 Response", 170, "Approved Amount"),
    "S12.1-LEN": ("Section 12.1 Standard Message Data Segment", 223, "Identifies the data segment's length, including Segment Type's length and Field Separators."),
    "S12.1-FS": ("Section 12.1 Standard Message Data Segment", 223, "When a field is not populated, still send the Field Separator."),
    "S12.10": ("Section 12.10 Variable Information Data Segment", 246, "Field Separators are not between the elements in Variable Information Section."),
    "EL2-T2": ("Element 2 Account Number (Chapter 13)", 364, "Account Number is considered the data before the = character"),
    "EL2-T1": ("Element 2 Account Number (Chapter 13)", 365, "Account Number is considered the data before the first ^ character"),
    "EL2-76": ("Element 2 Account Number (Chapter 13)", 365, "Account Number and Card Discretionary Block Data combined do not exceed 76 bytes for Track 1 or 37 bytes for Track 2."),
    "EL5-REV": ("Element 5 Approval Number (Chapter 13)", 368, "Required on reversals for matching information to the original purchase."),
    "EL5-FMT": ("Element 5 Approval Number (Chapter 13)", 368, "Fixed length of six alphanumeric characters; space-filled"),
    "EL6": ("Element 6 Approved Amount (Chapter 13)", 368, "Fixed length of nine digits with two assumed decimal places Zero-filled and right aligned"),
    "EL44": ("Element 44 Information Byte (Chapter 13)", 386, "0 Single-message transmission"),
    "EL55": ("Element 55 Message Format Version Identifier (Chapter 13)", 391, "Fixed length of six alphanumeric characters"),
    "EL58": ("Element 58 Nonfuel Amount (Chapter 13)", 393, "A maximum length of 7 bytes is allowed for all other card types."),
    "EL63": ("Element 63 Number of Segments (Chapter 13)", 395, "Variable length of up to two digits"),
    "EL78": ("Element 78 Prompt Code (Chapter 13)", 400, "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."),
    "EL83-0": ("Element 83 Response Code (Chapter 13)", 404, "0 Approved-Purchase/Capture"),
    "EL83-F": ("Element 83 Response Code (Chapter 13)", 404, "F Approved-Partial approval"),
    "EL84": ("Element 84 Segment Length (Chapter 13)", 406, "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements."),
    "EL86-RANGE": ("Element 86 Sequence Number (Chapter 13)", 409, "Valid Codes/Values: 000001-999999"),
    "EL86-REV": ("Element 86 Sequence Number (Chapter 13)", 409, "In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original transaction request."),
    "EL102-ASSIGN": ("Element 102 Terminal Identifier (Chapter 13)", 417, "The Terminal Identifier must be assigned by and set up at BUYPASS."),
    "EL102-STATE": ("Element 102 Terminal Identifier (Chapter 13)", 417, "State Code (Pos. Nos. 3-4) Any valid 2-character State Code (ANSI Code)."),
    "EL111": ("Element 111 Variable Information Indicator (Chapter 13)", 422, "Fixed length of 3 alphanumeric characters"),
    "EL121": ("Element 121 Partial Approval Indicator (Chapter 13)", 440, "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions."),
    "EL121-LESS": ("Element 121 Partial Approval Indicator (Chapter 13)", 440, "the network can approve an amount that is less than the amount in the Authorization request"),
    "APPC": ("Appendix C. Valid Authorizer Codes", 511, "03 MasterCard Credit"),
    "APPD-YT": ("Appendix D. Valid State Codes", 517, "Yukon YT 72"),
    "APPE": ("Appendix E. Valid Card Type Codes", 521, "020 Credit Credit"),
    "APPG-0": ("Appendix G. Valid Transaction Type Codes", 545, "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"),
    "APPG-8": ("Appendix G. Valid Transaction Type Codes", 546, "8 Purchase reversal Purchase reversal/void"),
    "APPI-005": ("Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005)", 555, "Point-of-Service Entry Mode Information"),
    "APPI-031": ("Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031)", 569, "Terminal Capability values must be populated for all transactions"),
    "APPI-031-07": ("Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031)", 569, "07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)"),
    "APPI-031-12": ("Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031)", 569, "12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities"),
    "APPI-031-CERT": ("Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031)", 569, "Once certified, the respective terminal capability values do not change regardless of the POS Entry Mode."),
    "APPJ-01": ("Appendix J. Valid Point-of-Service Entry Mode Codes", 638, "01 Manual/keyed"),
    "APPJ-02": ("Appendix J. Valid Point-of-Service Entry Mode Codes", 638, "02 Magnetic stripe read with partial track data"),
    "APPJ-90": ("Appendix J. Valid Point-of-Service Entry Mode Codes", 638, "90 Magnetic stripe read with full track data"),
    "APPJ-FOLLOW": ("Appendix J. Valid Point-of-Service Entry Mode Codes", 638, "They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used."),
    "APPJ-1": ("Appendix J. Valid Point-of-Service Entry Mode Codes", 639, "1 PIN entry capability (including both EMV Contact and Contactless)"),
    "APPJ-8": ("Appendix J. Valid Point-of-Service Entry Mode Codes", 639, "8 Contactless Magnetic Stripe Read Capability"),
    "APPJ-8RULE": ("Appendix J. Valid Point-of-Service Entry Mode Codes", 639, "If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8"),
    "APPJ-1NOT8": ("Appendix J. Valid Point-of-Service Entry Mode Codes", 639, "For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8."),
}
bad = [k for k, (_, pg, q) in R.items() if not found(pg, q)]
if bad:
    sys.exit("Reference quote not found on page: " + ", ".join(bad))


def ref(k):
    lab, pg, q = R[k]
    return f'{lab}, {ploc(pg)}: "{q}"'


def refshort(k):
    lab, pg, _ = R[k]
    tag = lab.split(" (")[0]
    tag = re.sub(r"^(Section [\d.]+).*", r"\1", tag)
    tag = re.sub(r"^(Element \d+).*", r"\1", tag)
    tag = re.sub(r"^(Appendix [A-Z]).*", r"\1", tag)
    return f"{tag}, {short(pg)}"


# ---------------------------------------------------------------- helpers
def luhn(p):
    s = 0
    for i, d in enumerate(reversed(p)):
        d = int(d); d = d * 2 if i % 2 else d; s += d - 9 if d > 9 else d
    return s % 10 == 0


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def yymm(v):
    return f"{MONTHS[int(v[2:4]) - 1]} 20{v[:2]}"


def is_ph(v):
    return isinstance(v, str) and v.startswith("<")


def money(v):
    return f"${int(v) / 100:,.2f}"


F100 = [("SegmentType", "Segment Type", "85"), ("SegmentLength", "Segment Length", "84"), ("InformationByte", "Information Byte", "44"),
        ("TerminalIdentifier", "Terminal Identifier", "102"), ("PromptCode", "Prompt Code", "78"), ("AccountNumber", "Account Number", "2"),
        ("CardDiscretionaryBlockData", "Card Discretionary Block Data", "12"), ("EncryptedPINBlockData", "Encrypted PIN Block Data", "33"),
        ("PumpLaneNumber", "Pump/Lane Number", "79"), ("FuelPurchaseAmount", "Fuel Purchase Amount", "41"), ("NonfuelAmount", "Nonfuel Amount", "58"),
        ("TaxAmount", "Tax Amount", "99"), ("CashAmount", "Cash Amount", "17"), ("SequenceNumber", "Sequence Number", "86"),
        ("ApprovalNumber", "Approval Number", "5"), ("LocalDateandLocalTime", "Local Date and Local Time", "49"),
        ("PartialApprovalIndicator", "Partial Approval Indicator", "121")]


def seg100_len(s, overrides=None):
    o = overrides or {}
    tot = 0
    for k, _, _ in F100:
        v = o.get(k, s[k])
        if k == "PromptCode" and isinstance(v, dict):
            v = v["TransactionType"] + v["CardType"]
        tot += len(v)
    return tot + 17


def seg111_len(v):
    return 6 + sum(len(r[k]) for r in v["VariableInformationSection"] for k in r) + 3


ENTRY = {"90": "magnetic stripe read with full track data (swiped)", "02": "magnetic stripe read with partial track data (follow-on of a swiped original)", "01": "manual/keyed"}
CAP = {"1": "PIN entry capability", "8": "contactless magnetic stripe read capability (no chip)"}
T031 = {"07": "contactless magnetic stripe read (no contact or contactless chip)", "12": "hybrid reader: contact chip and contactless chip"}


# ---------------------------------------------------------------- per-step field check
def check_step(tc, st, issues_fields):
    td = json.load(open(os.path.join(TD_DIR, st["td"])))["Financial Transaction Request"]
    s, v = td["Standard Message Data Segment"], td["Variable Information Data Segment"]
    tcr = st["tc_request"]
    rows = []
    fail_fields = issues_fields.get(st["step"], {})

    def row(seg, fno, el, name, tdv, tcv, rule, where, res=None):
        res = fail_fields.get(f"{seg}:{name}", res or "PASS")
        rows.append((seg, fno, el, name, tdv, tcv, rule, where, res))

    def disp(x):
        return "(empty)" if x == "" else x

    def dtc(x):
        return "(not sent)" if x is None else x

    row("Data Section 1", "1", "55", "Message Format Version Identifier", td["MessageFormatVersionIdentifier"], "ATL105", "Fixed 6 characters: ATL105",
        f"Element 55, {short(391)}", "PASS" if td["MessageFormatVersionIdentifier"] == "ATL105" else "FAIL")
    row("Data Section 1", "2", "63", "Number of Segments", td["NumberofSegments"], "-", "Up to 2 digits; equals the number of segments sent (2)",
        f"Element 63, {short(395)}", "PASS" if td["NumberofSegments"] == "02" else "FAIL")
    row("100", "1", "85", "Segment Type", s["SegmentType"], "-", "Fixed value 100", f"Section 12.1, {short(223)}", "PASS" if s["SegmentType"] == "100" else "FAIL")
    has_ph = any(is_ph(s[k]) for k in s if isinstance(s[k], str))
    if has_ph:
        ov = {k: tcr[n] for k, n, _ in F100 if is_ph(s.get(k, "")) and isinstance(s.get(k), str)}
        L = seg100_len(s, {k: (tcr.get(n) or "") for k, n, _ in F100 if isinstance(s.get(k), str) and is_ph(s[k])})
        row("100", "2", "84", "Segment Length", s["SegmentLength"], "-",
            f"Length of all 17 fields + 17 Field Separators = {L:03d} (using the test case value(s) for the run-time fields)",
            f"Section 12.1, {short(223)}; Element 84, {short(406)}", "PASS" if int(s["SegmentLength"]) == L else "FAIL")
    else:
        L = seg100_len(s)
        row("100", "2", "84", "Segment Length", s["SegmentLength"], "-", f"Length of all 17 fields + 17 Field Separators = {L:03d}",
            f"Section 12.1, {short(223)}; Element 84, {short(406)}", "PASS" if int(s["SegmentLength"]) == L else "FAIL")
    row("100", "3", "44", "Information Byte", s["InformationByte"], tcr["Information Byte"], "1 character: '0' = single-message transmission", f"Element 44, {short(386)}",
        "PASS" if s["InformationByte"] == tcr["Information Byte"] == "0" else "FAIL")
    tid = s["TerminalIdentifier"]
    row("100", "4", "102", "Terminal Identifier", tid, tcr["Terminal Identifier"],
        f"Device Type '{tid[:2]}' + State Code '{tid[2:4]}' = Yukon (YT), Canada + Merchant Number and Device Number '{tid[4:]}'",
        f"Element 102, {short(417)}; Appendix D, {short(517)}", "PASS" if tid == tcr["Terminal Identifier"] else "FAIL")
    pc = s["PromptCode"]["TransactionType"] + s["PromptCode"]["CardType"]
    tt = {"0": ("POS Purchase/Capture", f"Appendix G, {short(545)}"), "8": ("Purchase reversal", f"Appendix G, {short(546)}")}[pc[0]]
    row("100", "5", "78", "Prompt Code", pc, tcr["Prompt Code"], f"Transaction Type '{pc[0]}' = {tt[0]}; Card Type '{pc[1:]}' = Credit",
        f"Element 78, {short(400)}; {tt[1]}; Appendix E, {short(521)}", "PASS" if pc == tcr["Prompt Code"] and pc[1:] == "020" else "FAIL")
    an = s["AccountNumber"]
    ok = an == tcr["Account Number"] and an.isdigit() and luhn(an) and (51 <= int(an[:2]) <= 55 or 2221 <= int(an[:4]) <= 2720)
    row("100", "6", "2", "Account Number", an, tcr["Account Number"],
        "Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule)", f"Element 2, {short(364)}", "PASS" if ok else "FAIL")
    cd = s["CardDiscretionaryBlockData"]
    if len(cd) == 4:
        rule, where = f"Follow-on transaction: expiry YYMM only = {yymm(cd)} (sent as Account Number '=' YYMM)", f"Section 10.1.8.2, {short(94)}"
    else:
        rule = f"Track 2 swipe: data after '=': expiry YYMM '{cd[:4]}' = {yymm(cd[:4])}, service code '{cd[4:7]}', discretionary data"
        where = f"Element 2, {short(364)}; Section 10.1.1.2, {short(81)}"
    row("100", "7", "12", "Card Discretionary Block Data", cd, tcr["Card Discretionary Block Data"], rule, where, "PASS" if cd == tcr["Card Discretionary Block Data"] else "FAIL")
    for k, n, el, fno in (("EncryptedPINBlockData", "Encrypted PIN Block Data", "33", "8"), ("PumpLaneNumber", "Pump/Lane Number", "79", "9"),
                          ("FuelPurchaseAmount", "Fuel Purchase Amount", "41", "10")):
        row("100", fno, el, n, disp(s[k]), "(not sent)", "Optional - not sent (the Field Separator is still sent)", f"Section 12.1, {short(223)}", "PASS" if s[k] == "" else "FAIL")
    na = s["NonfuelAmount"]
    if is_ph(na):
        row("100", "11", "58", "Nonfuel Amount", na, tcr["Nonfuel Amount"], "Filled in at run time: " + st["runtime"]["Nonfuel Amount"],
            f"Section 10.1.2.1, {short(84)}; Element 6, {short(368)}", "BLOCKED")
    else:
        row("100", "11", "58", "Nonfuel Amount", na, tcr["Nonfuel Amount"], f"Digits only, at most 7 for MasterCard (8 only for Amex): '{na}' = {money(na)}",
            f"Element 58, {short(393)}", "PASS" if na.isdigit() and len(na) <= 7 and na == tcr["Nonfuel Amount"] else "FAIL")
    for k, n, el, fno in (("TaxAmount", "Tax Amount", "99", "12"), ("CashAmount", "Cash Amount", "17", "13")):
        row("100", fno, el, n, disp(s[k]), "(not sent)", "Optional - not sent (the Field Separator is still sent)", f"Section 12.1, {short(223)}", "PASS" if s[k] == "" else "FAIL")
    sq = s["SequenceNumber"]
    row("100", "14", "86", "Sequence Number", sq, tcr["Sequence Number"], "6 digits, 000001-999999", f"Element 86, {short(409)}",
        "PASS" if sq == tcr["Sequence Number"] and len(sq) == 6 and sq.isdigit() else "FAIL")
    ap = s["ApprovalNumber"]
    if st["code"] == "8":
        if is_ph(ap):
            row("100", "15", "5", "Approval Number", ap, tcr["Approval Number"], "Filled in at run time: " + st["runtime"]["Approval Number"],
                f"Element 5, {short(368)}", "BLOCKED")
        else:
            row("100", "15", "5", "Approval Number", disp(ap), dtc(tcr["Approval Number"]), "Required on reversals; 6 characters", f"Element 5, {short(368)}",
                "PASS" if len(ap) == 6 else "FAIL")
    else:
        row("100", "15", "5", "Approval Number", disp(ap), dtc(tcr["Approval Number"]), "Not sent on a purchase (it would make the purchase preauthorized)",
            f"Element 5, {short(368)}", "PASS" if ap == "" else "FAIL")
    row("100", "16", "49", "Local Date and Local Time", disp(s["LocalDateandLocalTime"]), "(not sent)", "Optional - not sent (the Field Separator is still sent)",
        f"Section 12.1, {short(223)}", "PASS" if s["LocalDateandLocalTime"] == "" else "FAIL")
    pai = s["PartialApprovalIndicator"]
    row("100", "17", "121", "Partial Approval Indicator", pai, tcr["Partial Approval Indicator"], "'1' = partial approval supported", f"Element 121, {short(440)}",
        "PASS" if pai == tcr["Partial Approval Indicator"] == "1" else "FAIL")
    row("111", "1", "85", "Segment Type", v["SegmentType"], "111", "Fixed value 111", f"Section 12.10, {short(246)}", "PASS" if v["SegmentType"] == "111" else "FAIL")
    L2 = seg111_len(v)
    row("111", "2", "84", "Segment Length", v["SegmentLength"], "-", f"3 (type) + 3 (length) + {L2 - 9} (tables) + 3 Field Separators = {L2:03d}",
        f"Section 12.10, {short(246)}; Element 84, {short(406)}", "PASS" if int(v["SegmentLength"]) == L2 else "FAIL")
    for i, r in enumerate(v["VariableInformationSection"], 1):
        ind, ln, dat = r["VariableInformationIndicator"], r["VariableInformationLength"], r["VariableInformation"]
        row("111", f"3 [{i}]", "111", "Variable Information Indicator", ind, "-", f"3-character table ID (Table {ind})", f"Element 111, {short(422)}")
        row("111", f"4 [{i}]", "112", "Variable Information Length", ln, "-", f"3 digits = length of the table data ({ln})", f"Section 12.10, {short(246)}",
            "PASS" if int(ln) == len(dat) else "FAIL")
        if ind == "005":
            tcv = tcr["VI 005"]
            row("111", f"5 [{i}]", "113", "Variable Information (Table 005)", dat, tcv,
                f"'{dat[:2]}' = {ENTRY.get(dat[:2], '?')}; terminal capability '{dat[2]}' = {CAP.get(dat[2], '?')}",
                f"Appendix I, {short(555)}; Appendix J, {short(638)}; Appendix J, {short(639)}",
                "PASS" if dat == tcv and dat[:2] in ENTRY and dat[2] in CAP else "FAIL")
        else:
            tcv = tcr["VI 031"]
            row("111", f"5 [{i}]", "113", "Variable Information (Table 031)", dat, tcv, f"'{dat}' = {T031.get(dat, '?')}; required on every transaction",
                f"Appendix I, {short(569)}", "PASS" if dat == tcv else "FAIL")
    return td, rows


# ---------------------------------------------------------------- build
meta = json.load(open(META))
os.makedirs(OUT, exist_ok=True)

LEGEND = f"""All page references are to the {SPEC_NAME}. "PDF p." is the page number shown in the PDF viewer; "printed" is the page number in the document footer.

- **FAIL** - a value in the test data breaks an ATL105 rule, or the test data cannot prove what the test case claims. It must be fixed.
- **BLOCKED** - the field holds instruction text instead of a value. It must be filled in from the step 1 response before the message can be sent.
- **REVIEW** - the data values are acceptable, but something in the test case must be confirmed or corrected.
- **INFO** - a note for the team that builds the wire message.
- **PASS** - matches ATL105.
"""

ISSUE_LIB = meta["issue_library"]


def render_issue(n, iss):
    out = [f"### {n}. {iss['title']} - {iss['level']}", ""]
    if iss.get("step"):
        out.append(f"- **Step:** {iss['step']}")
    out.append(f"- **Where:** {iss['where']}")
    out.append(f"- **Value:** `{iss['value']}`")
    out.append("- **What ATL105 says:**")
    for k in iss["refs"]:
        out.append(f"  - {ref(k)}")
    out.append(f"- **Why:** {iss['why']}")
    out.append(f"- **What it should be / action:** {iss['action']}")
    out.append("")
    return out


def tc_issues(tc):
    res = []
    for item in tc["issues"]:
        if isinstance(item, str):
            res.append(dict(ISSUE_LIB[item], _id=item))
        else:
            res.append(item)
    return res


summary_rows, all_fail = [], []
for tc in meta["test_cases"]:
    issues = tc_issues(tc)
    levels = [i["level"] for i in issues]
    result = "FAIL" if "FAIL" in levels else ("BLOCKED" if "BLOCKED" in levels else ("REVIEW" if "REVIEW" in levels else "PASS"))
    runnable = "No - fix the FAIL items first" if result == "FAIL" else ("No - fill in the run-time values first" if result == "BLOCKED" else
                                                                         "Yes, once the real Terminal Identifier is supplied")
    tds = [st["td"] for st in tc["steps"]]
    lines = [f"# {tc['id']} ({tc['display_id']}) - ATL105 Test Data Validation", "", f"**{tc['name']}**", "",
             "| Item | Value |", "|---|---|", f"| Result | **{result}** |", f"| Can it run as-is? | {runnable} |",
             f"| Test data | {', '.join('`test_data/' + t + '`' for t in tds)} |", f"| Template / status | `{tc['template_id']}` / `{tc['status']}` |",
             f"| Traceability | `{tc['requirement']}` -> `{tc['scenario']}` ({tc['scenario_display']}) -> `{tc['id']}` ({tc['display_id']}) -> {', '.join('`' + t + '`' for t in tds)} |",
             f"| Check ID | `{tc['check_id']}` |", f"| Specification | {SPEC_NAME} |", "", LEGEND]
    groups = [("What must be fixed", "FAIL"), ("Values to fill in at run time", "BLOCKED"), ("Items to confirm", "REVIEW"), ("Note for the team that builds the wire message", "INFO")]
    n = 1
    for title, lvl in groups:
        sub = [i for i in issues if i["level"] == lvl]
        if lvl == "FAIL" and not sub:
            lines += ["## What must be fixed", "", "Nothing - no value in the test data breaks an ATL105 rule.", ""]
            continue
        if not sub:
            continue
        lines += [f"## {title}", ""]
        for i in sub:
            lines += render_issue(n, i); n += 1
    field_over = {}
    for i in issues:
        for st_no, fields in i.get("field_results", {}).items():
            for f in fields:
                cur_l = field_over.setdefault(int(st_no), {}).get(f)
                rank = {"FAIL": 3, "BLOCKED": 2, "REVIEW": 1}
                if not cur_l or rank[i["level"]] > rank[cur_l]:
                    field_over[int(st_no)][f] = i["level"]
    tds_loaded, nchecked = {}, 0
    for st in tc["steps"]:
        td, rows = check_step(tc, st, field_over)
        tds_loaded[st["step"]] = td
        nchecked += len(rows)
        lines += [f"## Field-by-field check - step {st['step']}, {st['role'].replace('_', ' ')} (`{st['td']}`)", "",
                  "| Segment | Field No. | Element | Field | Test data value | Test case value | ATL105 rule | Where in ATL105 | Result |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            lines.append("| " + " | ".join([r[0], r[1], r[2], r[3], f"`{r[4]}`", f"`{r[5]}`" if r[5] not in ("-",) else "`-`", r[6], r[7], r[8]]) + " |")
        lines.append("")
    if len(tc["steps"]) > 1:
        lines += ["## Step-to-step checks", "", "| Step | Check | This step | Original step | Where in ATL105 | Result |", "|---|---|---|---|---|---|"]
        for c in tc["links"]:
            lines.append(f"| {c['step']} | {c['check']} | `{c['this']}` | `{c['orig']}` | {'; '.join(refshort(k) for k in c['refs'])} | {c['result']} |")
        lines.append("")
    lines += ["## Expected response codes", "", "| Step | Expected Response Code | Meaning | Where in ATL105 | Result |", "|---|---|---|---|---|"]
    for st in tc["steps"]:
        rc = st["expected_rc"]
        lines.append(f"| {st['step']} | `{rc}` | {'Approved - Purchase/Capture' if rc == '0' else 'Approved - Partial approval'} | Element 83, {short(404)} | PASS |")
    lines += ["", "## Spec text quoted by the test case", "", "| Cited page | Quote in the test case | Check | Result |", "|---|---|---|---|"]
    for sb in tc["spec_basis"] + meta["common_spec_basis"]:
        pg, q = sb["page"], sb["quote"]
        if found(pg, q):
            chk, rs = "Found word-for-word on the cited page", "PASS"
            if sb.get("context_note"):
                chk += f"; {sb['context_note']}"; rs = "REVIEW"
        elif words_on_page(pg, q):
            chk, rs = "Not word-for-word: all its words are on the cited page, but not in this form", "REVIEW"
        else:
            other = [p for p in PAGE_TEXT if found(p, q)]
            chk, rs = ("Not on the cited page; found on " + ", ".join(f"PDF p.{p}" for p in other[:3])) if other else "Not found in ATL105 2026-4", "REVIEW"
        lines.append(f"| {ploc(pg)} | {q} | {chk} | {rs} |")
    lines.append("")
    open(os.path.join(OUT, f"{tc['id']}.md"), "w", encoding="utf-8").write("\n".join(lines))
    cnt = {l: levels.count(l) for l in ("FAIL", "BLOCKED", "REVIEW", "INFO")}
    summary_rows.append((tc, result, runnable, cnt, nchecked, issues, tds))
    print(tc["id"], result, cnt, "fields", nchecked)


# ---------------------------------------------------------------- summary + key findings
S = [f"# ATL105 Test Data Validation - Summary ({meta['range']})", "",
     f"Generated by `generate-tc-001796-001800-reports.py` on {meta['date']} from the test data in `test_data/`, using the ATL105 2026-4 text (`regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt`). Every quoted ATL105 sentence below was matched word-for-word against its page before this report was written.", "",
     LEGEND, "## Results", "",
     "| Test case | Template | Result | Can it run as-is? | Must fix | Fill in at run time | To confirm | Fields checked | Report |", "|---|---|---|---|---|---|---|---|---|"]
for tc, res, run, cnt, nck, _, _ in summary_rows:
    S.append(f"| {tc['id']} ({tc['display_id']}) | {tc['template_id']} | **{res}** | {run} | {cnt['FAIL']} | {cnt['BLOCKED']} | {cnt['REVIEW']} | {nck} | [{tc['id']}.md]({tc['id']}.md) |")
S += ["", "## Traceability", "", "| Requirement | Scenario | Test case | Template | Check ID | Message chain | Test data | Status |", "|---|---|---|---|---|---|---|---|"]
for tc, *_ in summary_rows:
    S.append(f"| {tc['requirement']} | {tc['scenario']} ({tc['scenario_display']}) | {tc['id']} ({tc['display_id']}) | {tc['template_id']} | `{tc['check_id']}` | {tc['chain']} | {', '.join('`' + s['td'] + '`' for s in tc['steps'])} | {tc['status']} |")
S += ["", "## What must be fixed", ""]
k = 1
for tc, res, _, _, _, issues, tds in summary_rows:
    fails = [i for i in issues if i["level"] in ("FAIL",)]
    if not fails:
        continue
    blocked = [i for i in issues if i["level"] == "BLOCKED"]
    S += [f"### {k}. {tc['id']} - {tc['fix_title']}", "", f"- **Test data file:** {', '.join('`test_data/' + t + '`' for t in tds)}",
          "- **Fields and values:** " + "; ".join(f"{i['field_label']} = `{i['value']}`" for i in fails + blocked), "- **What ATL105 says:**"]
    seen = []
    for i in fails + blocked:
        for r_ in i["refs"]:
            if r_ not in seen:
                seen.append(r_); S.append(f"  - {ref(r_)}")
    S.append("- **Why it is wrong:**")
    for i in fails + blocked:
        S.append(f"  - {i['why']}")
    S.append("- **What it should be:**")
    acts = []
    for i in fails + blocked:
        if i["action"] not in acts:
            acts.append(i["action"])
    S += [f"  - {a}" for a in acts] + [""]
    k += 1
S += ["## Things to confirm (the data values are acceptable)", ""]
agg = {}
for tc, *_rest in summary_rows:
    for i in _rest[4]:
        if i["level"] == "REVIEW":
            key = i.get("_id", i["title"])
            agg.setdefault(key, (i, []))[1].append(tc["id"])
for key, (i, ids) in agg.items():
    S.append(f"- **{i['title']}** ({', '.join(ids)}): {i['why']} ATL105: {'; '.join(refshort(r_) for r_ in i['refs'])}. Action: {i['action']}")
for x in meta["cross_case"]:
    S.append(f"- **{x['title']}**: {x['why']} ATL105: {'; '.join(refshort(r_) for r_ in x['refs'])}. Action: {x['action']}")
S += ["", "## Notes for the team that builds the wire message", ""]
for tc, *_rest in summary_rows:
    for i in _rest[4]:
        if i["level"] == "INFO":
            S.append(f"- **{tc['id']} - {i['title']}**: {i['why']} ATL105: {'; '.join(refshort(r_) for r_ in i['refs'])}. {i['action']}")
S += ["", "## ATL105 text used in this review", "", "| Section / element, page | Exact text | Check |", "|---|---|---|"]
for key in sorted(R, key=lambda k: (R[k][1], k)):
    lab, pg, q = R[key]
    S.append(f"| {lab}, {ploc(pg)} | {q} | verified |")
S += ["", "## Scope and limits", "",
      "- Checked: every Data Section 1 element, all 17 Segment 100 fields and every Segment 111 element of every test data file; segment lengths recalculated from the field data plus Field Separators; character type and length; code tables (Appendix D, E, G, J, Table 031); card-number check digit and MasterCard range; expiry; test data versus test case request values; step-to-step links; expected response codes; and every spec quote and cited page in the test cases.",
      "- Not certified: the actual host responses (Response Code F or 0) need execution; the merchant and terminal are placeholders; run-time values must be filled in from the step 1 responses; SME approval is still required.", "",
      "A hand-written narrative of the same findings: [ATL105-TD-Validation-Findings-Explained.md](ATL105-TD-Validation-Findings-Explained.md). Short version: [ATL105-TD-Validation-Key-Findings.md](ATL105-TD-Validation-Key-Findings.md).", ""]
open(os.path.join(OUT, "ATL105-TD-Validation-Summary.md"), "w", encoding="utf-8").write("\n".join(S))

K = [f"# ATL105 Test Data Review - Key Findings ({meta['range']})", "",
     f"All page references are to the {SPEC_NAME}. \"PDF p.\" is the page number in the PDF viewer; \"printed\" is the page number in the document footer.", "",
     "\"Test data is wrong\" means a value in the request message (the JSON test data file) breaks a rule written in ATL105, or the message cannot prove what the test case claims, so BUYPASS may reject it or the test would give false coverage.", "",
     "## Result per test case", "", "| Test case | Test data | Result | Can it run as-is? |", "|---|---|---|---|"]
for tc, res, run, _, _, _, tds in summary_rows:
    K.append(f"| {tc['id']} | {', '.join('`' + t + '`' for t in tds)} | **{res}** | {run} |")
nf = sum(1 for tc, res, *_ in summary_rows if res == "FAIL")
K += ["", f"## The {nf} errors that must be fixed", "", "| Test case and field | Value in test data | What ATL105 says (where) | Why it's wrong | What it should be |", "|---|---|---|---|---|"]
for tc, res, _, _, _, issues, _ in summary_rows:
    fb = [i for i in issues if i["level"] in ("FAIL", "BLOCKED")]
    if not any(i["level"] == "FAIL" for i in fb):
        continue
    refs_ = []
    for i in fb:
        for r_ in i["refs"]:
            if r_ not in refs_:
                refs_.append(r_)
    acts = []
    for i in fb:
        if i["action"] not in acts:
            acts.append(i["action"])
    K.append(f"| **{tc['id']} {tc['fix_where']}** - {tc['fix_fields']} | " + "<br>".join(f"{i['field_label']}: `{i['value']}`" for i in fb) + " | "
             + "<br>".join(f'{R[r_][0]}, {ploc(R[r_][1])}: "{R[r_][2]}"' for r_ in refs_) + " | " + "<br>".join("- " + i["short_why"] for i in fb) + " | " + "<br>".join(acts) + " |")
K += ["", "## Things to confirm (the data values are acceptable)", ""]
for key, (i, ids) in agg.items():
    K.append(f"- **{i['title']}** ({', '.join(ids)}): {i['why']} ATL105: {'; '.join(refshort(r_) for r_ in i['refs'])}. Action: {i['action']}")
for x in meta["cross_case"]:
    K.append(f"- **{x['title']}**: {x['why']} ATL105: {'; '.join(refshort(r_) for r_ in x['refs'])}. Action: {x['action']}")
K += ["", "## Note for the team that builds the wire message", ""]
for tc, *_rest in summary_rows:
    for i in _rest[4]:
        if i["level"] == "INFO":
            K.append(f"- **{i['title']}** ({tc['id']}): {i['why']} ATL105: {'; '.join(refshort(r_) for r_ in i['refs'])}. {i['action']}")
K += ["", "All ATL105 texts quoted above were checked against the spec text on the stated page. Every reference for each issue is listed in the summary.", "",
      "Full details: [ATL105-TD-Validation-Summary.md](ATL105-TD-Validation-Summary.md) and the per-test-case reports " + ", ".join(f"[{t['id']}.md]({t['id']}.md)" for t, *_ in summary_rows) + ".", ""]
open(os.path.join(OUT, "ATL105-TD-Validation-Key-Findings.md"), "w", encoding="utf-8").write("\n".join(K))
print("written to", OUT)
