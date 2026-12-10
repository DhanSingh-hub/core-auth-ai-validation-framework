"""The ATL105 release pin: the pinned PDF and text are the ones in the repository, and a retired release is refused.

Run from regression-artifact-validator:  python -m unittest discover -s scripts -p test_atl105_spec_version.py
"""

import importlib.util
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location("atl105_spec_version", Path(__file__).with_name("atl105_spec_version.py"))
pin = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pin)


class SpecVersionPin(unittest.TestCase):
    def test_the_pinned_pdf_and_text_are_present_and_unchanged(self):
        self.assertEqual(pin.problems(), [])
        self.assertEqual(pin.release_of_text(pin.TEXT_PATH), pin.RELEASE)

    def test_a_retired_release_is_refused(self):
        retired = [pin.SPECS_DIR / f for files in pin.RETIRED.values() for f in files if f.endswith(".txt")]
        retired = [p for p in retired if p.is_file()]
        if not retired:
            self.skipTest("no retired ATL105 text in this checkout")
        for path in retired:
            with self.assertRaises(SystemExit):
                pin.require_release(pin.release_of_text(path), path.name)


if __name__ == "__main__":
    unittest.main()
