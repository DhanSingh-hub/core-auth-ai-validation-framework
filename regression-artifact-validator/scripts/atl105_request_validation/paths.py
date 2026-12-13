"""Fixed locations, scope allow/deny lists and the Stage A guard."""

from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = PACKAGE_DIR.parent
RAV_DIR = SCRIPTS_DIR.parent
FRAMEWORK_DIR = RAV_DIR.parent

SPEC_DIR = RAV_DIR / "specifications" / "ATL105" / "docs" / "specs"
SPEC_PDF = SPEC_DIR / "BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf"
SPEC_PDF_SHA256 = "660DB85A28B4DE4CC7FFF9288A1E1D45BA7D26967BD436C5D713252535CCD43F"
SPEC_TEXT_DIR = SPEC_DIR / "atl105-2026-5"

RULEBOOK_DIR = PACKAGE_DIR / "rulebook"

DEFAULT_DELIVERY = RAV_DIR / "Full-run-11_Dec"
# One dated output folder per validation run of a delivery: test-output\<delivery>_<YYYY-MM-DD>\. Kept short on purpose:
# Windows MAX_PATH (260) is reached quickly under the OneDrive root.
OUTPUT_PARENT = RAV_DIR / "test-output"
# A delivered run folder holds SEALED.json (command `seal`); the validator never writes into a sealed folder again.
SEAL_FILE = "SEALED.json"


def is_sealed(root: Path) -> bool:
    return (Path(root) / SEAL_FILE).is_file()


def output_root(delivery: Path = DEFAULT_DELIVERY, day: str = None) -> Path:
    """test-output\\<delivery>_<YYYY-MM-DD>; when that folder is sealed, the first unsealed ..._run2, ..._run3, ..."""
    import datetime
    base = OUTPUT_PARENT / f"{Path(delivery).name}_{day or datetime.date.today().isoformat()}"
    root, n = base, 1
    while is_sealed(root):
        n += 1
        root = base.with_name(f"{base.name}_run{n}")
    return root


DEFAULT_OUTPUT_ROOT = output_root()

# Stage A (pilot on mastercard_credit) was signed off for continuation by the user on 2026-12-13; Stage B runs every BR
# folder of the delivery. A BR is any folder that holds requirements_scenarios/business_requirements.json.
STAGE_A_ALLOWLIST = ("mastercard_credit",)

# In-scope artifacts (relative to a BR folder). JSON/JSONL are the source of truth.
IN_SCOPE_FILES = {
    "business_requirements": "requirements_scenarios/business_requirements.json",
    "business_scenarios": "requirements_scenarios/business_scenarios.json",
    "scenario_supporting_rules": "requirements_scenarios/scenario_supporting_rules.json",
    "follow_on_leg_combinations": "requirements_scenarios/follow_on_leg_combinations.csv",
    "test_cases": "test_cases/test_cases.jsonl",
}
IN_SCOPE_TEST_DATA_GLOB = "test_data/*.json"

# Never opened and never a defect source.
DENYLIST = (
    "MANIFEST.json", "build_manifest.json", "run_set.json", "DELIVERY_CONTRACT.md",
    "coverage/", "reports/", "test_data_meta/",
    "requirements_scenarios/validation_report.json",
    "requirements_scenarios/open_pair_questions.csv",
    "requirements_scenarios/open_pair_questions.json",
    "requirements_scenarios/excluded_combinations.csv",
    "test_cases/coverage_report.json", "test_cases/test_case_validation.json",
    "test_cases/test_case_skips.json", "test_cases/capability_sources.json",
    "test_cases/rule_evidence_sources.json", "test_cases/client_flow_coverage.csv",
    "test_cases/client_flow_coverage.md",
)


class ScopeError(RuntimeError):
    """Raised when a request would leave the approved scope."""


def list_brs(delivery: Path = DEFAULT_DELIVERY) -> list:
    delivery = Path(delivery)
    return sorted(p.name for p in delivery.iterdir()
                  if p.is_dir() and (p / IN_SCOPE_FILES["business_requirements"]).is_file())


def guard_br(br_folder: str, delivery: Path = DEFAULT_DELIVERY) -> str:
    if br_folder not in list_brs(delivery):
        raise ScopeError(f"'{br_folder}' is not a BR folder of {Path(delivery).name} "
                         "(a BR folder holds requirements_scenarios/business_requirements.json).")
    return br_folder
