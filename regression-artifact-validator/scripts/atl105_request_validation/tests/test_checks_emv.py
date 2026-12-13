"""Unit tests for the EMV family checks (REQ-EMV-001..019) on small synthetic test data."""

import json
import unittest
from types import SimpleNamespace

from atl105_request_validation import engine, model, registry
from atl105_request_validation.checks import emv  # noqa: F401  (registers the checks)
from atl105_request_validation.paths import RULEBOOK_DIR

RULES = {r["rule_id"]: r for r in json.loads((RULEBOOK_DIR / "rules_emv.json").read_text(encoding="utf-8"))["rules"]}
DELIVERY = SimpleNamespace(folder="unit", br={}, scenarios=[])
EMV_FTR = "EMV Financial Transaction Request"
FTR = "Financial Transaction Request"
SEG = "EMV Request Data Segment"


def tlv(tag, value_hex):
    n = len(value_hex) // 2
    length = f"{n:02X}" if n < 0x80 else (f"81{n:02X}" if n < 0x100 else f"82{n:04X}")
    return tag + length + value_hex


BASE_ITEMS = [tlv("5F2A", "0840"), tlv("5F34", "01"), tlv("82", "5800"), tlv("84", "A0000000041010"),
              tlv("9F06", "A0000000041010"), tlv("9F02", "000000001500"), tlv("9F26", "3DFA0C48051F7DC1")]


def chip(items=None, prefix=None):
    body = "".join(BASE_ITEMS if items is None else items)
    return (prefix if prefix is not None else f"{len(body) // 2:04d}") + body


def segment(chip_hex=None, **override):
    data = chip() if chip_hex is None else chip_hex
    seg = {"SegmentType": "130", "SegmentLength": None, "CAPublicKeyFileChecksum": "2012091700000100000102171",
           "EMVCardSequenceNumber": "001", "EMVChipDataLength": f"{len(data) // 2:03d}", "EMVChipData": data,
           "EMVAdditionalInformationIndicator": "001", "EMVAdditionalInformationLength": "006",
           "EMVAdditionalInformation": "EMVYES"}
    seg.update(override)
    if seg["SegmentLength"] is None:
        # 3 + 4 + 25 + 3 + 3 + chip bytes + 3 + 3 + 6 + 7 separators (2026-5 section 12.20)
        seg["SegmentLength"] = f"{3 + 4 + 25 + 3 + 3 + len(data) // 2 + 3 + 3 + 6 + 7:04d}"
    return seg


def td(seg130=None, vi005="051", message=EMV_FTR):
    msg = {"MessageFormatVersionIdentifier": "ATL105", "NumberofSegments": "03",
           "Standard Message Data Segment": {"SegmentType": "100", "SegmentLength": "121"},
           "Variable Information Data Segment": {
               "SegmentType": "111", "SegmentLength": "026",
               "VariableInformationSection": [{"VariableInformationIndicator": "005", "VariableInformationLength": "003",
                                               "VariableInformation": vi005}]}}
    if seg130 is not None:
        msg[SEG] = seg130
    return model.TDFile(rel="test_data/TD-UNIT.json", path=None, data={message: msg})


def run(rule_id, test_data, leg=None, request=None, polarity="Positive", negative_class=None):
    leg = leg or {"step": 1, "role": "purchase", "code": "0", "entry_code": "05", "message": EMV_FTR,
                  "follow_on": False}
    tc = model.TestCase({"id": "TC-UNIT", "display_id": "U1", "polarity": polarity, "negative_class": negative_class,
                         "tx_legs": [leg]}, 1)
    step = model.Step(tc, 1, leg, request or {}, None, test_data, "")
    tc.steps = [step]
    rule = RULES[rule_id]
    findings = list(registry.REGISTRY[rule_id](registry.Ctx(rule, DELIVERY, None, tc=tc, step=step)) or ())
    return findings, rule, tc, step


def findings(rule_id, test_data, **kw):
    return run(rule_id, test_data, **kw)[0]


class CorrectRequestTest(unittest.TestCase):
    def test_correct_emv_request_passes_every_rule(self):
        for rule_id in RULES:
            with self.subTest(rule_id=rule_id):
                self.assertEqual(findings(rule_id, td(segment())), [])

    def test_correct_financial_request_without_segment_130_passes(self):
        leg = {"step": 1, "role": "purchase", "code": "0", "entry_code": "90", "message": FTR, "follow_on": False}
        for rule_id in RULES:
            with self.subTest(rule_id=rule_id):
                self.assertEqual(findings(rule_id, td(None, vi005="901", message=FTR), leg=leg), [])


class SegmentLengthTest(unittest.TestCase):
    def test_value_counting_hex_characters_is_caught(self):
        seg = segment()
        hex_count = int(seg["SegmentLength"]) + len(seg["EMVChipData"]) // 2
        out = findings("REQ-EMV-001", td(segment(SegmentLength=f"{hex_count:04d}")))
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0].expected, seg["SegmentLength"])
        self.assertEqual(out[0].pattern, "chip-data-counted-as-hex-characters")

    def test_value_without_final_separator_is_caught(self):
        seg = segment()
        out = findings("REQ-EMV-001", td(segment(SegmentLength=f"{int(seg['SegmentLength']) - 1:04d}")))
        self.assertEqual([f.pattern for f in out], ["final-separator-not-counted"])

    def test_three_digit_width_and_maximum(self):
        value = segment()["SegmentLength"]
        out = findings("REQ-EMV-002", td(segment(SegmentLength=value.lstrip("0"))))
        self.assertEqual((out[0].pattern, out[0].corrected), ("width-3", value))
        self.assertEqual(findings("REQ-EMV-002", td(segment(SegmentLength="3100")))[0].pattern, "out-of-range>3043")


class ChipDataTest(unittest.TestCase):
    def test_chip_data_length_in_hex_characters_is_caught(self):
        data = chip()
        out = findings("REQ-EMV-003", td(segment(EMVChipDataLength=f"{len(data):03d}")))
        self.assertEqual(len(out), 1)
        self.assertEqual((out[0].actual, out[0].expected, out[0].pattern),
                         (f"{len(data):03d}", f"{len(data) // 2:03d}", "counts-hex-characters"))
        self.assertEqual(out[0].element, "EMVChipDataLength")

    def test_chip_data_length_in_bytes_passes(self):
        data = chip()
        self.assertEqual(findings("REQ-EMV-003", td(segment(EMVChipDataLength=f"{len(data) // 2:03d}"))), [])

    def test_missing_or_non_hex_chip_data(self):
        self.assertEqual(findings("REQ-EMV-004", td(segment(chip_hex="", EMVChipDataLength="000")))[0].pattern, "empty")
        self.assertEqual(findings("REQ-EMV-004", td(segment(chip_hex="01ZZ")))[0].pattern, "not-hex")
        self.assertEqual(findings("REQ-EMV-004", td(segment(chip_hex="0145A")))[0].pattern, "odd-length")

    def test_table_length_prefix(self):
        body_bytes = len(chip()) // 2 - 2
        wrong = findings("REQ-EMV-005", td(segment(chip(prefix=f"{body_bytes + 1:04d}"))))
        self.assertEqual(wrong[0].pattern, "table-length-mismatch")
        self.assertEqual(wrong[0].corrected[:4], f"{body_bytes:04d}")
        total = findings("REQ-EMV-005", td(segment(chip(prefix=f"{body_bytes + 2:04d}"))))
        self.assertEqual(total[0].pattern, "table-length-equals-total")
        self.assertEqual(findings("REQ-EMV-005", td(segment(chip(prefix="01A5"))))[0].pattern, "table-length-not-bcd")

    def test_tlv_truncation_and_value_cap(self):
        truncated = chip(BASE_ITEMS[:-1] + [BASE_ITEMS[-1][:-2]])
        self.assertEqual([f.pattern for f in findings("REQ-EMV-006", td(segment(truncated)))], ["value-truncated"])
        long_value = chip(BASE_ITEMS + [tlv("9F10", "00" * 256)])
        self.assertEqual([f.pattern for f in findings("REQ-EMV-006", td(segment(long_value)))], ["value-over-255"])
        self.assertEqual(findings("REQ-EMV-006", td(segment(chip(BASE_ITEMS + [tlv("9F10", "00" * 255)])))), [])

    def test_pan_and_track2_tags_are_forbidden(self):
        with_pan = chip(BASE_ITEMS + [tlv("5A", "5116415707786596")])
        out = findings("REQ-EMV-007", td(segment(with_pan)))
        self.assertEqual(out[0].pattern, "tag-5A")
        self.assertEqual(out[0].corrected, chip())

    def test_application_identifier_required(self):
        no_aid = chip([i for i in BASE_ITEMS if not i.startswith(("84", "9F06"))])
        self.assertEqual(findings("REQ-EMV-008", td(segment(no_aid)))[0].pattern, "no-aid-tag")
        only_df = chip([i for i in BASE_ITEMS if not i.startswith("9F06")])
        self.assertEqual(findings("REQ-EMV-008", td(segment(only_df))), [])

    def test_duplicate_tag(self):
        doubled = chip(BASE_ITEMS + [tlv("9F02", "000000002000")])
        out = findings("REQ-EMV-019", td(segment(doubled)))
        self.assertEqual([f.pattern for f in out], ["duplicate-tag"])


class CardSequenceTest(unittest.TestCase):
    def test_format(self):
        self.assertEqual((lambda f: (f.pattern, f.corrected))(
            findings("REQ-EMV-009", td(segment(EMVCardSequenceNumber="1")))[0]), ("width-1", "001"))
        self.assertEqual(findings("REQ-EMV-009", td(segment(EMVCardSequenceNumber="100")))[0].pattern, "out-of-range")
        self.assertEqual(findings("REQ-EMV-009", td(segment(EMVCardSequenceNumber="0A1")))[0].pattern, "charset")
        self.assertEqual(findings("REQ-EMV-009", td(segment(EMVCardSequenceNumber="   "))), [])

    def test_matches_tag_5f34_or_is_space_filled(self):
        out = findings("REQ-EMV-010", td(segment(EMVCardSequenceNumber="002")))
        self.assertEqual((out[0].expected, out[0].pattern), ("001", "differs-from-5F34"))
        no_5f34 = chip([i for i in BASE_ITEMS if not i.startswith("5F34")])
        out = findings("REQ-EMV-010", td(segment(no_5f34, EMVCardSequenceNumber="001")))
        self.assertEqual((out[0].expected, out[0].pattern), ("   ", "not-space-filled-without-5F34"))
        self.assertEqual(findings("REQ-EMV-010", td(segment(no_5f34, EMVCardSequenceNumber="   "))), [])


class AdditionalInformationTest(unittest.TestCase):
    def test_indicator_and_table_value(self):
        self.assertEqual(findings("REQ-EMV-011", td(segment(EMVAdditionalInformationIndicator="002")))[0].pattern,
                         "indicator-not-allowed")
        self.assertEqual(findings("REQ-EMV-011", td(segment(EMVAdditionalInformation="EMVMAY")))[0].pattern,
                         "table-data-not-allowed")
        self.assertEqual(findings("REQ-EMV-011", td(segment(EMVAdditionalInformation="EMVNOT"))), [])

    def test_section_absent(self):
        seg = segment()
        for key in ("EMVAdditionalInformationIndicator", "EMVAdditionalInformationLength", "EMVAdditionalInformation"):
            del seg[key]
        self.assertEqual(findings("REQ-EMV-011", td(seg))[0].pattern, "section-absent")

    def test_length_must_match_information(self):
        out = findings("REQ-EMV-012", td(segment(EMVAdditionalInformationLength="005")))
        self.assertEqual((out[0].expected, out[0].pattern), ("006", "mismatch"))


class ChecksumTest(unittest.TestCase):
    def test_format_when_populated(self):
        self.assertEqual(findings("REQ-EMV-013", td(segment(CAPublicKeyFileChecksum="123")))[0].pattern, "length-3")
        self.assertEqual(findings("REQ-EMV-013", td(segment(CAPublicKeyFileChecksum="2012091700000100000102A71")))[0]
                         .pattern, "non-numeric")
        self.assertEqual(findings("REQ-EMV-013", td(segment(CAPublicKeyFileChecksum=""))), [])

    def test_presence_rule_is_quarantined_but_detects_empty(self):
        self.assertEqual(RULES["REQ-EMV-014"]["status"], "quarantined")
        self.assertEqual(findings("REQ-EMV-014", td(segment(CAPublicKeyFileChecksum="")))[0].pattern, "empty")


class PresenceTest(unittest.TestCase):
    def test_emv_request_without_segment_130(self):
        out = findings("REQ-EMV-015", td(None))
        self.assertEqual((out[0].segment, out[0].element), (SEG, None))
        reversal = {"step": 2, "role": "timeout_reversal", "code": "Z", "entry_code": "05",
                    "message": "Time-out Reversal", "follow_on": True}
        self.assertEqual(findings("REQ-EMV-015", td(None), leg=reversal), [])

    def test_declared_missing_segment_negative_is_suppressed(self):
        request = {SEG: {"EMV Chip Data": {"method": "deliberate_violation_missing_segment", "value": None}}}
        out, rule, tc, step = run("REQ-EMV-015", td(None), request=request, polarity="Negative",
                                  negative_class="deliberate_violation_missing_segment")
        self.assertEqual(engine.suppression(out[0], rule, tc, step), "negative_target_segment")

    def test_segment_130_in_financial_transaction_request(self):
        out = findings("REQ-EMV-016", td(segment(), message=FTR))
        self.assertEqual(out[0].pattern, "segment-130-outside-emv-request")

    def test_initial_chip_read_without_segment_130(self):
        leg = {"step": 1, "role": "purchase", "code": "0", "entry_code": "05", "message": FTR, "follow_on": False}
        out = findings("REQ-EMV-017", td(None, vi005="051", message=FTR), leg=leg)
        self.assertEqual(out[0].pattern, "entry-mode-05-without-segment-130")
        completion = dict(leg, step=2, role="completion", message="Purchase/Capture", follow_on=True)
        self.assertEqual(findings("REQ-EMV-017", td(None, vi005="051", message=FTR), leg=completion), [])
        self.assertEqual(findings("REQ-EMV-017", td(None, vi005="011", message=FTR), leg=leg), [])

    def test_business_rule_negative_is_exempt(self):
        leg = {"step": 1, "role": "moto_auth_only", "code": "B", "entry_code": "05", "message": FTR, "follow_on": False}
        out, rule, tc, step = run("REQ-EMV-017", td(None, vi005="051", message=FTR), leg=leg, polarity="Negative",
                                  negative_class="business_rule")
        self.assertEqual(engine.suppression(out[0], rule, tc, step), "negative_class_exempt:business_rule")

    def test_segment_130_with_fallback_or_swipe_entry_mode(self):
        for mode in ("791", "801", "901"):
            with self.subTest(mode=mode):
                out = findings("REQ-EMV-018", td(segment(), vi005=mode))
                self.assertEqual(out[0].pattern, f"segment-130-with-entry-mode-{mode[:2]}")
        self.assertEqual(findings("REQ-EMV-018", td(segment(), vi005="071")), [])


class ParserTest(unittest.TestCase):
    def test_two_byte_tag_rule_follows_element_190(self):
        parsed = emv.parse_chip(bytes.fromhex(chip([tlv("DF81", "01")])))
        self.assertTrue(parsed["complete"])
        self.assertEqual([item[1] for item in parsed["items"]], ["DF81"])


if __name__ == "__main__":
    unittest.main()
