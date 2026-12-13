"""ATL105 2026-5 request-level validation of AI-generated BR, scenario, test case and test data artifacts.

Design principle: AI finds and reviews; code proves. Every value, count and quote that reaches a
report is recomputed from the delivery files or machine-verified against the ATL105 2026-5 text.
"""

ENGINE_NAME = "atl105-request-validation"
ENGINE_VERSION = "0.1.0"
SPEC_VERSION = "2026-5"
