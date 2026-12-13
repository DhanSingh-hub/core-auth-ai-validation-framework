"""Check registry, per-invocation context and the Finding record.

A check is a function registered for one rule id:

    from ..registry import check

    @check("REQ-MSG-001")
    def segment_length_100(ctx):
        ...
        yield ctx.finding(pointer=..., actual=..., expected=..., segment=..., element=...)

The rule's `scope` decides how often the function is called:
    td        once per test case step that has a parsed test data file (ctx.tc, ctx.step)
    tc        once per test case (ctx.tc; ctx.step is None)
    scenario  once per scenario (ctx.scenario)
    br        once per BR (ctx.delivery.br)
    tc_set    once per BR after all test cases, with ctx.tc_summaries (compact per-TC records)
Negative-target and value-kind suppression is applied centrally by the engine, not by checks.
"""

import hashlib
from dataclasses import asdict, dataclass

from .jsonio import dumps_value

REGISTRY = {}


def check(rule_id: str):
    def register(fn):
        if rule_id in REGISTRY and REGISTRY[rule_id] is not fn:
            raise ValueError(f"check already registered for {rule_id}")
        REGISTRY[rule_id] = fn
        fn.rule_id = rule_id
        return fn
    return register


@dataclass
class Finding:
    rule_id: str
    br: str
    json_pointer: str
    actual: str
    expected: str
    tc_id: str = None
    tc_display_id: str = None
    step: int = None
    role: str = None
    file: str = None
    corrected: str = None
    segment: str = None
    element: str = None
    item_index: int = None
    sub_field: str = None
    value_kind: str = None
    polarity: str = None
    note: str = None
    pattern: str = None
    entity: str = None
    entity_kind: str = "td"
    suppressed: str = None
    instance_id: str = ""
    cluster_id: str = ""

    def finalize(self):
        key = "|".join(str(x) for x in (self.br, self.tc_id or self.entity, self.step, self.file,
                                         self.json_pointer, self.rule_id))
        self.instance_id = hashlib.sha1(key.encode("utf-8")).hexdigest()[:16]
        return self

    def to_dict(self):
        return asdict(self)


class Ctx:
    def __init__(self, rule, delivery, spec, tc=None, step=None, scenario=None, tc_summaries=None):
        self.rule = rule
        self.params = (rule.get("check") or {}).get("params") or {}
        self.delivery = delivery
        self.spec = spec
        self.tc = tc
        self.step = step
        self.scenario = scenario
        self.tc_summaries = tc_summaries

    def finding(self, *, pointer, actual, expected, file=None, segment=None, element=None, item_index=None,
                sub_field=None, step=None, corrected=None, note=None, pattern=None, value_kind=None,
                entity=None, entity_kind=None, tc=None) -> Finding:
        tc = tc or self.tc
        step = step or self.step
        scope = self.rule.get("scope")
        if entity_kind is None:
            entity_kind = {"td": "td", "tc": "tc", "tc_set": "tc", "scenario": "scenario", "br": "br"}.get(scope, "td")
        if file is None:
            if step is not None and step.td is not None and entity_kind == "td":
                file = step.td.rel
            elif tc is not None and entity_kind == "tc":
                file = "test_cases/test_cases.jsonl"
            elif entity_kind == "scenario":
                file = "requirements_scenarios/business_scenarios.json"
            elif entity_kind == "br":
                file = "requirements_scenarios/business_requirements.json"
        if value_kind is None and step is not None and segment and element:
            value_kind = step.value_kind(segment, element, item_index, sub_field)
        if entity is None:
            if entity_kind == "scenario" and self.scenario is not None:
                entity = self.scenario.get("id")
            elif entity_kind == "br":
                entity = self.delivery.br.get("id")
        return Finding(
            rule_id=self.rule["rule_id"], br=self.delivery.folder, json_pointer=pointer,
            actual=dumps_value(actual), expected=dumps_value(expected),
            tc_id=tc.id if tc is not None else None, tc_display_id=tc.display_id if tc is not None else None,
            step=step.index if step is not None else None, role=step.role if step is not None else None,
            file=file, corrected=None if corrected is None else dumps_value(corrected), segment=segment,
            element=element, item_index=item_index, sub_field=sub_field, value_kind=value_kind,
            polarity=tc.polarity if tc is not None else None, note=note, pattern=pattern, entity=entity,
            entity_kind=entity_kind)
