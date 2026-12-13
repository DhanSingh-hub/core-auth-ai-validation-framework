"""Launcher for the ATL105 2026-5 request-level validation package (used by framework.ps1 and VS Code tasks).

Example: python scripts/run-atl105-request-validation.py all --br mastercard_credit
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from atl105_request_validation.__main__ import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
